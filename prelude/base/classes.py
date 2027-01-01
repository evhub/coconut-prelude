#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6c80c811

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
        from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
        _coconut_after_mypy()
    else:
        from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
    return example if (_coconut.isinstance)(example, type) else type(example)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_of)  #102 (line in Coconut source)


def _is_plain_tuple(example: T.Any) -> bool:  #106 (line in Coconut source)
    return _type_of(example) is tuple  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_plain_tuple)  #106 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def _is_data(x: T.Any) -> bool:  #110 (line in Coconut source)
    """Whether x is a value of a data type."""  #111 (line in Coconut source)
    if TYPE_CHECKING:  #112 (line in Coconut source)
        return (_coconut.isinstance)(x, tuple) and not (_is_plain_tuple)(x) and (hasattr)(x, "_fields")  #112 (line in Coconut source)
    else:  #112 (line in Coconut source)
        _coconut_tail_operand_0 = (_coconut.isinstance)(x, tuple)  #112 (line in Coconut source)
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
                if all(((_coconut.isinstance)(c, str) and len(c) == 1 for c in chars))  #132 (line in Coconut source)
                else list(chars))  #133 (line in Coconut source)
        _coconut_case_example_1 = _coconut_sentinel  #135 (line in Coconut source)
        if _is_subtype(_coconut_case_example_1, (bytes, bytearray)):  #135 (line in Coconut source)
            byte_values = tuple(items)  #136 (line in Coconut source)
            return (  #137 (line in Coconut source)
                list(byte_values)  #138 (line in Coconut source)
                if not all(((_coconut.isinstance)(b, int) and 0 <= b < 256 for b in byte_values))  #139 (line in Coconut source)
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
                        if all(((_coconut.isinstance)(c, str) and len(c) == 1 for c in chars))  #132 (line in Coconut source)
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
                    if not all(((_coconut.isinstance)(b, int) and 0 <= b < 256 for b in byte_values)):  #139 (line in Coconut source)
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
        return (_coconut.isinstance)(x, Expected) or (  #158 (line in Coconut source)
            type(x).__name__ == "Expected"  #159 (line in Coconut source)
            and (hasattr)(x, "and_then") and  #160 (line in Coconut source)
            (hasattr)(x, "result_or_else"))  #161 (line in Coconut source)
    else:  #158 (line in Coconut source)
        _coconut_tail_operand_1 = (_coconut.isinstance)(x, Expected)  #158 (line in Coconut source)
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
    return _is_function(example) and not (_coconut.isinstance)(example, type)  #167 (line in Coconut source)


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
    def _filled(empty_value: T.Any, example: T.Any) -> T.Any:  #197 (line in Coconut source)
        """
    mempty for a data type, with a mempty in one of its fields resolved too, if what's in
    the same field of example says how: Dual("") rather than Dual(mempty).
    """  #197 (line in Coconut source)

        _coconut_case_item_5 = empty_value  #203 (line in Coconut source)
        if _coconut.bool():  #203 (line in Coconut source)
            _coconut_case_m_0 = _coconut_sentinel  #203 (line in Coconut source)
            _coconut_case_example_16 = example  #203 (line in Coconut source)
            if type(_coconut_case_m_0) is type(_coconut_case_example_16):  #203 (line in Coconut source)
                fields, examples = (tuple)(tuple.__iter__(_coconut_case_m_0)), (tuple)(tuple.__iter__(_coconut_case_example_16))  #204 (line in Coconut source)
                return (  #205 (line in Coconut source)
                    type(_coconut_case_example_16)(*map(_filled_field, fields, examples))  #206 (line in Coconut source)
                    if len(fields) == len(examples)  #207 (line in Coconut source)
                    and any(((_coconut.isinstance)(x, Mempty) for x in fields)) else _coconut_case_m_0)  #208 (line in Coconut source)
        _coconut_case_m_1 = empty_value  #211 (line in Coconut source)
        return _coconut_case_m_1  #211 (line in Coconut source)


else:  #197 (line in Coconut source)
    @_coconut_tco  #197 (line in Coconut source)
    @_coconut_match_params('1 empty_value, example', {"empty_value": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #197 (line in Coconut source)
    def _filled(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #197 (line in Coconut source)
        """
    mempty for a data type, with a mempty in one of its fields resolved too, if what's in
    the same field of example says how: Dual("") rather than Dual(mempty).
    """  #197 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #197 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #197 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #197 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #197 (line in Coconut source)
        if not _coconut_match_check_3:  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #203 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #203 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #203 (line in Coconut source)
                if (_is_data)(_coconut_match_temp_30):  #203 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_30  #203 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_31  #203 (line in Coconut source)
                    if not _coconut_match_kwargs:  #203 (line in Coconut source)
                        _coconut_match_check_3 = True  #203 (line in Coconut source)
            if _coconut_match_check_3:  #203 (line in Coconut source)
                m = _coconut_match_set_name_m  #203 (line in Coconut source)
                example = _coconut_match_set_name_example  #203 (line in Coconut source)
                if type(m) is type(example):  #203 (line in Coconut source)

                    fields, examples = (tuple)(tuple.__iter__(m)), (tuple)(tuple.__iter__(example))  #204 (line in Coconut source)
                    if len(fields) == len(examples) and any(((_coconut.isinstance)(x, Mempty) for x in fields)):  #207 (line in Coconut source)
                        return _coconut_tail_call_of(type(example))(*map(_filled_field, fields, examples))  #206 (line in Coconut source)
                    return m  #209 (line in Coconut source)
                else:  #203 (line in Coconut source)
                    _coconut_match_check_3 = False  #203 (line in Coconut source)

        if not _coconut_match_check_3:  #211 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #211 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("m" not in _coconut_match_kwargs):  #211 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[0]  #211 (line in Coconut source)
                if not _coconut_match_kwargs:  #211 (line in Coconut source)
                    _coconut_match_check_3 = True  #211 (line in Coconut source)
            if _coconut_match_check_3:  #211 (line in Coconut source)
                m = _coconut_match_set_name_m  #211 (line in Coconut source)

                return m  #211 (line in Coconut source)



        if _coconut_match_check_3 is False:  #197 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _filled', _coconut_match_args, _coconut_match_kwargs)  #197 (line in Coconut source)




if TYPE_CHECKING:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    def _filled_field(field: T.Any, example: T.Any) -> T.Any:  #214 (line in Coconut source)
        """A field of a mempty, as in _filled."""  #214 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(Mempty, _coconut.typing.cast(Mempty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #217 (line in Coconut source)
        if _coconut.is_instance(field, _coconut_case_instance_0):  #218 (line in Coconut source)
            m = field  #218 (line in Coconut source)
            return (safe_call(mempty_as, example).expect_error(TypeError).result_or(m))  #218 (line in Coconut source)
        x = field  #220 (line in Coconut source)
        return x  #220 (line in Coconut source)


else:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    @_coconut_match_params('1 field, example', {"field": 'T.Any', "example": 'T.Any', "return": 'T.Any'})  #214 (line in Coconut source)
    def _filled_field(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #214 (line in Coconut source)
        """A field of a mempty, as in _filled."""  #214 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #214 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #214 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #214 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #214 (line in Coconut source)
        if not _coconut_match_check_4:  #217 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #217 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #217 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #217 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #217 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_32, Mempty):  #217 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_32  #217 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_33  #217 (line in Coconut source)
                    if not _coconut_match_kwargs:  #217 (line in Coconut source)
                        _coconut_match_check_4 = True  #217 (line in Coconut source)
            if _coconut_match_check_4:  #217 (line in Coconut source)
                m = _coconut_match_set_name_m  #217 (line in Coconut source)
                example = _coconut_match_set_name_example  #217 (line in Coconut source)

                return _coconut_tail_call_of(safe_call(mempty_as, example).expect_error(TypeError).result_or)(m)  #218 (line in Coconut source)

        if not _coconut_match_check_4:  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #220 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #220 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #220 (line in Coconut source)
                if not _coconut_match_kwargs:  #220 (line in Coconut source)
                    _coconut_match_check_4 = True  #220 (line in Coconut source)
            if _coconut_match_check_4:  #220 (line in Coconut source)
                x = _coconut_match_set_name_x  #220 (line in Coconut source)

                return x  #220 (line in Coconut source)



        if _coconut_match_check_4 is False:  #214 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _filled_field', _coconut_match_args, _coconut_match_kwargs)  #214 (line in Coconut source)




if TYPE_CHECKING:  #223 (line in Coconut source)
    @_coconut_tco  #223 (line in Coconut source)
    def mempty_as(example: T.Any) -> T.Any:  #223 (line in Coconut source)
        """Implementation of mempty at the type of example."""  #223 (line in Coconut source)

        _coconut_case_example_17 = example  #226 (line in Coconut source)
        if (defines)(_coconut_case_example_17, "__mempty__"):  #226 (line in Coconut source)
            return ((_filled)(method(_coconut_case_example_17, "__mempty__")(), _coconut_case_example_17))  #227 (line in Coconut source)
        _coconut_case_example_18 = _coconut_sentinel  #229 (line in Coconut source)
        if _coconut_case_example_18 is None or _coconut_case_example_18 is type(None):  #229 (line in Coconut source)
            return None  #229 (line in Coconut source)
        _coconut_case_example_19 = _coconut_sentinel  #230 (line in Coconut source)
        if _is_plain_tuple(_coconut_case_example_19) and not (_coconut.isinstance)(_coconut_case_example_19, type):  #232 (line in Coconut source)
            return tuple((mempty_as(x) for x in _coconut_case_example_19))  #233 (line in Coconut source)
        _coconut_case_item_6 = example  #234 (line in Coconut source)
        if _coconut.bool():  #234 (line in Coconut source)
            _coconut_case_example_20 = _coconut_sentinel  #234 (line in Coconut source)
            return const(mempty)  #234 (line in Coconut source)
        _coconut_case_example_21 = _coconut_sentinel  #235 (line in Coconut source)
        if _is_subtype(_coconut_case_example_21, (bool, int, float, complex)):  #235 (line in Coconut source)
            raise TypeError(  #236 (line in Coconut source)
                "numbers have multiple Monoid instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #237 (line in Coconut source)
        _coconut_case_item_7 = example  #239 (line in Coconut source)
        if _coconut.bool():  #239 (line in Coconut source)
            _coconut_case_example_22 = _coconut_sentinel  #239 (line in Coconut source)
            return rebuild(_coconut_case_example_22, ())  #239 (line in Coconut source)
        _coconut_case_example_23 = _coconut_sentinel  #240 (line in Coconut source)
        return noInstance("Monoid", _coconut_case_example_23)  #240 (line in Coconut source)


else:  #223 (line in Coconut source)
    @_coconut_tco  #223 (line in Coconut source)
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #223 (line in Coconut source)
    def mempty_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #223 (line in Coconut source)
        """Implementation of mempty at the type of example."""  #223 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #223 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #223 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #223 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #223 (line in Coconut source)
        if not _coconut_match_check_5:  #226 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #226 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #226 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_34  #226 (line in Coconut source)
                if not _coconut_match_kwargs:  #226 (line in Coconut source)
                    _coconut_match_check_5 = True  #226 (line in Coconut source)
            if _coconut_match_check_5:  #226 (line in Coconut source)
                example = _coconut_match_set_name_example  #226 (line in Coconut source)
                if (defines)(example, "__mempty__"):  #226 (line in Coconut source)

                    return _coconut_tail_call_of((_filled))(method(example, "__mempty__")(), example)  #227 (line in Coconut source)
                else:  #226 (line in Coconut source)
                    _coconut_match_check_5 = False  #226 (line in Coconut source)

        if not _coconut_match_check_5:  #229 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #229 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #229 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #229 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_35  #229 (line in Coconut source)
                if not _coconut_match_kwargs:  #229 (line in Coconut source)
                    _coconut_match_check_5 = True  #229 (line in Coconut source)
            if _coconut_match_check_5:  #229 (line in Coconut source)
                example = _coconut_match_set_name_example  #229 (line in Coconut source)
                if example is None or example is type(None):  #229 (line in Coconut source)

                    return None  #229 (line in Coconut source)
                else:  #229 (line in Coconut source)
                    _coconut_match_check_5 = False  #229 (line in Coconut source)

        if not _coconut_match_check_5:  #230 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #230 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #230 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #230 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_36  #230 (line in Coconut source)
                if not _coconut_match_kwargs:  #230 (line in Coconut source)
                    _coconut_match_check_5 = True  #230 (line in Coconut source)
            if _coconut_match_check_5:  #230 (line in Coconut source)
                example = _coconut_match_set_name_example  #230 (line in Coconut source)
                if _is_plain_tuple(example) and not (_coconut.isinstance)(example, type):  #232 (line in Coconut source)

                    return tuple((mempty_as(x) for x in example))  #233 (line in Coconut source)
                else:  #232 (line in Coconut source)
                    _coconut_match_check_5 = False  #230 (line in Coconut source)

        if not _coconut_match_check_5:  #234 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #234 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #234 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #234 (line in Coconut source)
                if (_function_value)(_coconut_match_temp_37):  #234 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_37  #234 (line in Coconut source)
                    if not _coconut_match_kwargs:  #234 (line in Coconut source)
                        _coconut_match_check_5 = True  #234 (line in Coconut source)
            if _coconut_match_check_5:  #234 (line in Coconut source)
                example = _coconut_match_set_name_example  #234 (line in Coconut source)

                return const(mempty)  #234 (line in Coconut source)

        if not _coconut_match_check_5:  #235 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #235 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #235 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #235 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_38  #235 (line in Coconut source)
                if not _coconut_match_kwargs:  #235 (line in Coconut source)
                    _coconut_match_check_5 = True  #235 (line in Coconut source)
            if _coconut_match_check_5:  #235 (line in Coconut source)
                example = _coconut_match_set_name_example  #235 (line in Coconut source)
                if _is_subtype(example, (bool, int, float, complex)):  #235 (line in Coconut source)

                    raise TypeError(  #236 (line in Coconut source)
                        "numbers have multiple Monoid instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #237 (line in Coconut source)
                else:  #235 (line in Coconut source)
                    _coconut_match_check_5 = False  #235 (line in Coconut source)

        if not _coconut_match_check_5:  #239 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #239 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #239 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #239 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_39):  #239 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_39  #239 (line in Coconut source)
                    if not _coconut_match_kwargs:  #239 (line in Coconut source)
                        _coconut_match_check_5 = True  #239 (line in Coconut source)
            if _coconut_match_check_5:  #239 (line in Coconut source)
                example = _coconut_match_set_name_example  #239 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, ())  #239 (line in Coconut source)

        if not _coconut_match_check_5:  #240 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #240 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #240 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #240 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_40  #240 (line in Coconut source)
                if not _coconut_match_kwargs:  #240 (line in Coconut source)
                    _coconut_match_check_5 = True  #240 (line in Coconut source)
            if _coconut_match_check_5:  #240 (line in Coconut source)
                example = _coconut_match_set_name_example  #240 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Monoid", example)  #240 (line in Coconut source)



        if _coconut_match_check_5 is False:  #223 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mempty_as', _coconut_match_args, _coconut_match_kwargs)  #223 (line in Coconut source)




if TYPE_CHECKING:  #243 (line in Coconut source)
    @_coconut_tco  #243 (line in Coconut source)
    def empty_as(example: T.Any) -> T.Any:  #243 (line in Coconut source)
        """Implementation of empty (the Alternative identity) at the type of example."""  #243 (line in Coconut source)

        _coconut_case_example_24 = example  #246 (line in Coconut source)
        if (defines)(_coconut_case_example_24, "__empty__"):  #246 (line in Coconut source)
            return method(_coconut_case_example_24, "__empty__")()  #246 (line in Coconut source)
        # (a monad transformer's: the inner monad's)
        _coconut_case_example_25 = _coconut_sentinel  #248 (line in Coconut source)
        if (defines)(_coconut_case_example_25, "__controlT__"):  #248 (line in Coconut source)
            return method(_coconut_case_example_25, "__controlT__")(  #248 (line in Coconut source)
                lambda _: empty)  #249 (line in Coconut source)
        _coconut_case_item_8 = example  #251 (line in Coconut source)
        if _coconut.bool():  #251 (line in Coconut source)
            _coconut_case_example_26 = _coconut_sentinel  #251 (line in Coconut source)
            return rebuild(_coconut_case_example_26, ())  #251 (line in Coconut source)
        _coconut_case_example_27 = _coconut_sentinel  #252 (line in Coconut source)
        return noInstance("Alternative", _coconut_case_example_27)  #252 (line in Coconut source)


else:  #243 (line in Coconut source)
    @_coconut_tco  #243 (line in Coconut source)
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #243 (line in Coconut source)
    def empty_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #243 (line in Coconut source)
        """Implementation of empty (the Alternative identity) at the type of example."""  #243 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #243 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #243 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #243 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #243 (line in Coconut source)
        if not _coconut_match_check_6:  #246 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #246 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #246 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #246 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_41  #246 (line in Coconut source)
                if not _coconut_match_kwargs:  #246 (line in Coconut source)
                    _coconut_match_check_6 = True  #246 (line in Coconut source)
            if _coconut_match_check_6:  #246 (line in Coconut source)
                example = _coconut_match_set_name_example  #246 (line in Coconut source)
                if (defines)(example, "__empty__"):  #246 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__empty__"))()  #246 (line in Coconut source)

                else:  #246 (line in Coconut source)
                    _coconut_match_check_6 = False  #246 (line in Coconut source)

        if not _coconut_match_check_6:  #248 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #248 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #248 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #248 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_42  #248 (line in Coconut source)
                if not _coconut_match_kwargs:  #248 (line in Coconut source)
                    _coconut_match_check_6 = True  #248 (line in Coconut source)
            if _coconut_match_check_6:  #248 (line in Coconut source)
                example = _coconut_match_set_name_example  #248 (line in Coconut source)
                if (defines)(example, "__controlT__"):  #248 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__controlT__"))(  #248 (line in Coconut source)
                        lambda _: empty)  #249 (line in Coconut source)
                else:  #248 (line in Coconut source)
                    _coconut_match_check_6 = False  #248 (line in Coconut source)

        if not _coconut_match_check_6:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #251 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #251 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #251 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_43):  #251 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_43  #251 (line in Coconut source)
                    if not _coconut_match_kwargs:  #251 (line in Coconut source)
                        _coconut_match_check_6 = True  #251 (line in Coconut source)
            if _coconut_match_check_6:  #251 (line in Coconut source)
                example = _coconut_match_set_name_example  #251 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(example, ())  #251 (line in Coconut source)

        if not _coconut_match_check_6:  #252 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #252 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #252 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #252 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_44  #252 (line in Coconut source)
                if not _coconut_match_kwargs:  #252 (line in Coconut source)
                    _coconut_match_check_6 = True  #252 (line in Coconut source)
            if _coconut_match_check_6:  #252 (line in Coconut source)
                example = _coconut_match_set_name_example  #252 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Alternative", example)  #252 (line in Coconut source)



        if _coconut_match_check_6 is False:  #243 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def empty_as', _coconut_match_args, _coconut_match_kwargs)  #243 (line in Coconut source)




class Pure(_coconut.collections.namedtuple("Pure", ('val',)), Polymorphic):  #255 (line in Coconut source)
    """
    pure(x) before it knows what Applicative it's in;
    resolved using the __pure__ method (see asTypeOf)
    """  #259 (line in Coconut source)

    __slots__ = ()  #255 (line in Coconut source)
    _coconut_is_data = True  #255 (line in Coconut source)
    __match_args__ = ('val',)  #255 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #255 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #255 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #255 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #255 (line in Coconut source)
    def __eq__(self, other):  #255 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #255 (line in Coconut source)
    def __hash__(self):  #255 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #255 (line in Coconut source)
    if not TYPE_CHECKING:  #255 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #255 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #255 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #255 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #255 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (val,) = _coconut.data_field_getters(1)  #255 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #255 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #255 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #255 (line in Coconut source)
        __iter_getitem__ = None  #255 (line in Coconut source)

    @_coconut_tco  #261 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #261 (line in Coconut source)
        return _coconut_tail_call_of(pure_as)(self.val, example)  #262 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #264 (line in Coconut source)
        return Pure(func(self.val))  #265 (line in Coconut source)


    @_coconut_tco  #267 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #267 (line in Coconut source)
        return _coconut_tail_call_of(func)(self.val)  #268 (line in Coconut source)


    def __call__(self, *args: T.Any, **kwargs: T.Any) -> T.Any:  #270 (line in Coconut source)
        """pure in the function (reader) Applicative ignores its argument"""  #271 (line in Coconut source)
        return self.val  #272 (line in Coconut source)


    def __repr__(self) -> str:  #274 (line in Coconut source)
        return "pure(" + repr(self.val) + ")"  #275 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('val',))  #275 (line in Coconut source)

class Fail(_coconut.collections.namedtuple("Fail", ('msg',)), Polymorphic):  #278 (line in Coconut source)
    """
    fail(msg) before it knows what MonadFail it's in;
    resolved using the __fail__ method (see asTypeOf)
    """  #282 (line in Coconut source)

    __slots__ = ()  #278 (line in Coconut source)
    _coconut_is_data = True  #278 (line in Coconut source)
    __match_args__ = ('msg',)  #278 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #278 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #278 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #278 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #278 (line in Coconut source)
    def __eq__(self, other):  #278 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #278 (line in Coconut source)
    def __hash__(self):  #278 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #278 (line in Coconut source)
    if not TYPE_CHECKING:  #278 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #278 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #278 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #278 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #278 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #278 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #278 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #278 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #278 (line in Coconut source)
        __iter_getitem__ = None  #278 (line in Coconut source)

    @_coconut_tco  #284 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #284 (line in Coconut source)
        return _coconut_tail_call_of(fail_as)(self.msg, example)  #285 (line in Coconut source)


    def __bool__(self) -> bool:  #287 (line in Coconut source)
        return False  #287 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #289 (line in Coconut source)
        return self  #289 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #291 (line in Coconut source)
        return self  #291 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #293 (line in Coconut source)
        return []  #293 (line in Coconut source)


    def __repr__(self) -> str:  #295 (line in Coconut source)
        return "fail(" + repr(self.msg) + ")"  #296 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #296 (line in Coconut source)

class Deferred(_coconut.collections.namedtuple("Deferred", ('inner', 'op')), Polymorphic):  #299 (line in Coconut source)
    """
    The result of fmap, etc., on a placeholder that can't be applied until
    the placeholder's type is known (like lift(m) or liftIO(io)); resolving
    it resolves inner and then applies op.
    """  #304 (line in Coconut source)

    __slots__ = ()  #299 (line in Coconut source)
    _coconut_is_data = True  #299 (line in Coconut source)
    __match_args__ = ('inner', 'op')  #299 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #299 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #299 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #299 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #299 (line in Coconut source)
    def __eq__(self, other):  #299 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #299 (line in Coconut source)
    def __hash__(self):  #299 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #299 (line in Coconut source)
    if not TYPE_CHECKING:  #299 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #299 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #299 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #299 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #299 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner, op,) = _coconut.data_field_getters(2)  #299 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #299 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #299 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #299 (line in Coconut source)
        __iter_getitem__ = None  #299 (line in Coconut source)

    @_coconut_tco  #306 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #306 (line in Coconut source)
        return _coconut_tail_call_of(_resolve_chain)(self, example)  #306 (line in Coconut source)


    @_coconut_tco  #308 (line in Coconut source)
    def resolve_with(self, inner: T.Any, example: T.Any) -> T.Any:  #308 (line in Coconut source)
        return _coconut_tail_call_of(self.op)(inner)  #308 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #310 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #311 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #313 (line in Coconut source)
        return DeferredBind(self, func)  #314 (line in Coconut source)


    def __repr__(self) -> str:  #316 (line in Coconut source)
        return "<deferred " + repr(self.inner) + ">"  #316 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inner', 'op'))  #316 (line in Coconut source)

class DeferredBind(_coconut.collections.namedtuple("DeferredBind", ('inner', 'func')), Polymorphic):  #319 (line in Coconut source)
    """
    Like Deferred, for bind: what func returns is resolved at the same type
    as inner, so it's clear by then that it's in that monad.
    """  #323 (line in Coconut source)

    __slots__ = ()  #319 (line in Coconut source)
    _coconut_is_data = True  #319 (line in Coconut source)
    __match_args__ = ('inner', 'func')  #319 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #319 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #319 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #319 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #319 (line in Coconut source)
    def __eq__(self, other):  #319 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #319 (line in Coconut source)
    def __hash__(self):  #319 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #319 (line in Coconut source)
    if not TYPE_CHECKING:  #319 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #319 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #319 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #319 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #319 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner, func,) = _coconut.data_field_getters(2)  #319 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #319 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #319 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #319 (line in Coconut source)
        __iter_getitem__ = None  #319 (line in Coconut source)

    @_coconut_tco  #325 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #325 (line in Coconut source)
        return _coconut_tail_call_of(_resolve_chain)(self, example)  #325 (line in Coconut source)


    @_coconut_tco  #327 (line in Coconut source)
    def resolve_with(self, inner: T.Any, example: T.Any) -> T.Any:  #327 (line in Coconut source)
        return _coconut_tail_call_of((bind))(inner, (_coconut_base_compose(self.func, (_coconut_complex_partial(asTypeOf, {1: example}, 2, ()), 0, False))))  #328 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #330 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #331 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #333 (line in Coconut source)
        return DeferredBind(self, func)  #334 (line in Coconut source)


    def __repr__(self) -> str:  #336 (line in Coconut source)
        return "<deferred " + repr(self.inner) + ">"  #336 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inner', 'func'))  #336 (line in Coconut source)

def _resolve_chain(x: T.Any, example: T.Any) -> T.Any:  #339 (line in Coconut source)
    """
    Resolves what the innermost of some Deferreds is about, and then does what
    each of them is for: mapM makes as many as there are elements, so they
    can't resolve each other.
    """  #344 (line in Coconut source)
    links = (  #345 (line in Coconut source)
        (list)(  #349 (line in Coconut source)
        (takewhile)(_coconut_complex_partial(isinstance, {1: (Deferred, DeferredBind)}, 2, ()),  #348 (line in Coconut source)
        (iterate)(((lambda _coconut_obj: _coconut_obj.inner) if TYPE_CHECKING else _coconut.operator.attrgetter("inner")), x))))  #347 (line in Coconut source)
    return reduce(  #351 (line in Coconut source)
        lambda inner, link: (asTypeOf)(link.resolve_with(inner, example), example),  #352 (line in Coconut source)
        reversed(links),  #353 (line in Coconut source)
        (asTypeOf)(links[-1].inner, example))  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolve_chain)  #339 (line in Coconut source)


class ByType(_coconut.collections.namedtuple("ByType", ('name', 'at')), Polymorphic):  #358 (line in Coconut source)
    """
    A class method's result before its type is known, for methods that the
    prelude looks up with a function: at(example) gives it at a type.
    """  #362 (line in Coconut source)

    __slots__ = ()  #358 (line in Coconut source)
    _coconut_is_data = True  #358 (line in Coconut source)
    __match_args__ = ('name', 'at')  #358 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #358 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #358 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #358 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #358 (line in Coconut source)
    def __eq__(self, other):  #358 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #358 (line in Coconut source)
    def __hash__(self):  #358 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #358 (line in Coconut source)
    if not TYPE_CHECKING:  #358 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #358 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #358 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #358 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #358 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, at,) = _coconut.data_field_getters(2)  #358 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #358 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #358 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #358 (line in Coconut source)
        __iter_getitem__ = None  #358 (line in Coconut source)

    @_coconut_tco  #364 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #364 (line in Coconut source)
        return _coconut_tail_call_of(self.at)(example)  #365 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #367 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #368 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #370 (line in Coconut source)
        return DeferredBind(self, func)  #371 (line in Coconut source)


    def __repr__(self) -> str:  #373 (line in Coconut source)
        return f"<{self.name}>"  #373 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'at'))  #373 (line in Coconut source)

class Lift(_coconut.collections.namedtuple("Lift", ('m',)), Polymorphic):  #376 (line in Coconut source)
    """
    lift(m) before it knows what monad transformer it's lifting into;
    resolved using the __lift__ method (see asTypeOf)
    """  #380 (line in Coconut source)

    __slots__ = ()  #376 (line in Coconut source)
    _coconut_is_data = True  #376 (line in Coconut source)
    __match_args__ = ('m',)  #376 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #376 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #376 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #376 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #376 (line in Coconut source)
    def __eq__(self, other):  #376 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #376 (line in Coconut source)
    def __hash__(self):  #376 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #376 (line in Coconut source)
    if not TYPE_CHECKING:  #376 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #376 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #376 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #376 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #376 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #376 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #376 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #376 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #376 (line in Coconut source)
        __iter_getitem__ = None  #376 (line in Coconut source)

    @_coconut_tco  #382 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #382 (line in Coconut source)
        if (defines)(example, "__lift__"):  #384 (line in Coconut source)
            return _coconut_tail_call_of(method(example, "__lift__"))(self.m)  #383 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("MonadTrans", example)  #385 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #388 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #389 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #391 (line in Coconut source)
        return DeferredBind(self, func)  #392 (line in Coconut source)


    def __repr__(self) -> str:  #394 (line in Coconut source)
        return "lift(" + repr(self.m) + ")"  #394 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m',))  #394 (line in Coconut source)

class LiftIO(_coconut.collections.namedtuple("LiftIO", ('io',)), Polymorphic):  #397 (line in Coconut source)
    """
    liftIO(io) before it knows what monad it's lifting into;
    resolved using the __liftIO__ method (see asTypeOf)
    """  #401 (line in Coconut source)

    __slots__ = ()  #397 (line in Coconut source)
    _coconut_is_data = True  #397 (line in Coconut source)
    __match_args__ = ('io',)  #397 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #397 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #397 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #397 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #397 (line in Coconut source)
    def __eq__(self, other):  #397 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #397 (line in Coconut source)
    def __hash__(self):  #397 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #397 (line in Coconut source)
    if not TYPE_CHECKING:  #397 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #397 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #397 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #397 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #397 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (io,) = _coconut.data_field_getters(1)  #397 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #397 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #397 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #397 (line in Coconut source)
        __iter_getitem__ = None  #397 (line in Coconut source)

    @_coconut_tco  #403 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #403 (line in Coconut source)
        if (defines)(example, "__liftIO__"):  #405 (line in Coconut source)
            return _coconut_tail_call_of(method(example, "__liftIO__"))(self.io)  #404 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("MonadIO", example)  #406 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #409 (line in Coconut source)
        return Deferred(self, _coconut_partial(fmap, func))  #410 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #412 (line in Coconut source)
        return DeferredBind(self, func)  #413 (line in Coconut source)


    def __repr__(self) -> str:  #415 (line in Coconut source)
        return "liftIO(" + repr(self.io) + ")"  #415 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('io',))  #415 (line in Coconut source)

def lift(m: T.Any) -> T.Any:  #418 (line in Coconut source)
    """
    lift :: (MonadTrans t, Monad m) => m a -> t m a
    -- lift is overridden by the static __lift__ method of monad transformers
    """  #422 (line in Coconut source)
    return Lift(m)  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lift)  #418 (line in Coconut source)


def liftIO(io: T.Any) -> T.Any:  #426 (line in Coconut source)
    """
    liftIO :: MonadIO m => IO a -> m a
    -- liftIO is overridden by the static __liftIO__ method (which IO and
    --  the monad transformers define)
    """  #431 (line in Coconut source)
    return LiftIO(io)  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftIO)  #426 (line in Coconut source)


class Mempty(_coconut.collections.namedtuple("Mempty", ()), Polymorphic):  #435 (line in Coconut source)
    """
    mempty before it knows what Monoid it's in;
    resolved using the __mempty__ method (see asTypeOf)
    """  #439 (line in Coconut source)

    __slots__ = ()  #435 (line in Coconut source)
    _coconut_is_data = True  #435 (line in Coconut source)
    __match_args__ = ()  #435 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #435 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #435 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #435 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #435 (line in Coconut source)
    def __eq__(self, other):  #435 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #435 (line in Coconut source)
    def __hash__(self):  #435 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #435 (line in Coconut source)
    if not TYPE_CHECKING:  #435 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #435 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #435 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #435 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #435 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #435 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #435 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #435 (line in Coconut source)
        __iter_getitem__ = None  #435 (line in Coconut source)

    @_coconut_tco  #441 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #441 (line in Coconut source)
        return _coconut_tail_call_of(mempty_as)(example)  #442 (line in Coconut source)


    def __mappend__(self, other: T.Any) -> T.Any:  #444 (line in Coconut source)
        return other  #444 (line in Coconut source)


    def __repr__(self) -> str:  #446 (line in Coconut source)
        return "mempty"  #446 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #446 (line in Coconut source)

class Empty(_coconut.collections.namedtuple("Empty", ()), Polymorphic):  #449 (line in Coconut source)
    """
    empty before it knows what Alternative it's in;
    resolved using the __empty__ method (see asTypeOf)
    """  #453 (line in Coconut source)

    __slots__ = ()  #449 (line in Coconut source)
    _coconut_is_data = True  #449 (line in Coconut source)
    __match_args__ = ()  #449 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #449 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #449 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #449 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #449 (line in Coconut source)
    def __eq__(self, other):  #449 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #449 (line in Coconut source)
    def __hash__(self):  #449 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #449 (line in Coconut source)
    if not TYPE_CHECKING:  #449 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #449 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #449 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #449 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #449 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #449 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #449 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #449 (line in Coconut source)
        __iter_getitem__ = None  #449 (line in Coconut source)

    @_coconut_tco  #455 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #455 (line in Coconut source)
        return _coconut_tail_call_of(empty_as)(example)  #456 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #458 (line in Coconut source)
        return self  #458 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #460 (line in Coconut source)
        return self  #460 (line in Coconut source)


    def __alt__(self, other: T.Any) -> T.Any:  #462 (line in Coconut source)
        return other  #462 (line in Coconut source)


    def __repr__(self) -> str:  #464 (line in Coconut source)
        return "empty"  #464 (line in Coconut source)


    #: mempty :: Monoid a => a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #464 (line in Coconut source)

mempty: T.Any = Mempty()  #468 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #468 (line in Coconut source)

#: empty :: Alternative f => f a
empty: T.Any = Empty()  #471 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #471 (line in Coconut source)


def pure(x: T.Any) -> T.Any:  #474 (line in Coconut source)
    """
    pure :: Applicative f => a -> f a
    -- pure is overridden by the __pure__ method;
    --  until it meets a value of a concrete Applicative,
    --  pure(x) is a placeholder that acts like any Applicative
    """  #480 (line in Coconut source)
    return Pure(x)  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pure)  #474 (line in Coconut source)


return_ = pure  #484 (line in Coconut source)


def fail(msg: str) -> T.Any:  #487 (line in Coconut source)
    """
    fail :: MonadFail m => String -> m a
    -- fail is overridden by the __fail__ method
    """  #491 (line in Coconut source)
    return Fail(msg)  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fail)  #487 (line in Coconut source)


_RESOLUTION_LIMIT = 8  #495 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #498 (line in Coconut source)

@_coconut_tco  #503 (line in Coconut source)
def asTypeOf(x: _coconut_typevar_A_1, y: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #498 (line in Coconut source)
    """
    asTypeOf :: a -> a -> a
    -- asTypeOf(x, y) is x, but with the placeholders pure(...), fail(...),
    --  mempty, and empty resolved to the type of y
    """  #503 (line in Coconut source)
    if (_coconut.isinstance)(x, (Polymorphic, Generalizable)):  #504 (line in Coconut source)
        return _coconut_tail_call_of(_resolve)(x, y)  #505 (line in Coconut source)
    return x  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asTypeOf)  #498 (line in Coconut source)


@_coconut_tco  #509 (line in Coconut source)
def _resolve(x: T.Any, y: T.Any, depth: int=0) -> T.Any:  #509 (line in Coconut source)
    while True:  #509 (line in Coconut source)
        if (  #510 (line in Coconut source)
            depth < _RESOLUTION_LIMIT  #511 (line in Coconut source)
            and (_coconut.isinstance)(x, Polymorphic)  #512 (line in Coconut source)
            and not (_coconut.isinstance)(y, Polymorphic)):  #513 (line in Coconut source)
            try:  #515 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_0  #515 (line in Coconut source)
            except _coconut.NameError:  #515 (line in Coconut source)
                _coconut_tre_check_0 = False  #515 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #515 (line in Coconut source)
                (x, y, depth,) = (x.resolve_as(y), y, depth + 1,)  #515 (line in Coconut source)
                continue  #515 (line in Coconut source)
            else:  #515 (line in Coconut source)
                return _coconut_tail_call_of(_resolve)(x.resolve_as(y), y, depth + 1)  #515 (line in Coconut source)

        if ((_coconut.isinstance)(  #516 (line in Coconut source)
            x, Generalizable) and not (isinstance)(  #517 (line in Coconut source)
            y, type(x)) and  #518 (line in Coconut source)
            ((defines)(y, "__lift__") or (defines)(y, x._primitive))):  #519 (line in Coconut source)
            try:  #521 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_0  #521 (line in Coconut source)
            except _coconut.NameError:  #521 (line in Coconut source)
                _coconut_tre_check_0 = False  #521 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #521 (line in Coconut source)
                (x, y, depth,) = (x.generalize(), y, depth,)  #521 (line in Coconut source)
                continue  #521 (line in Coconut source)
            else:  #521 (line in Coconut source)
                return _coconut_tail_call_of(_resolve)(x.generalize(), y, depth)  #521 (line in Coconut source)

        return x  #522 (line in Coconut source)
        return None  #509 (line in Coconut source)


_coconut_recursive_func_0 = _resolve  #509 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolve)  #509 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #525 (line in Coconut source)

def asActionOf(x: _coconut_typevar_A_2, example: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #525 (line in Coconut source)
    """asTypeOf, for running actions, where it's a mistake if x turns out to be something else."""  #526 (line in Coconut source)
    resolved = (asTypeOf)(x, example)  #527 (line in Coconut source)
    if (isinstance)(resolved, type(example)):  #528 (line in Coconut source)
        return resolved  #529 (line in Coconut source)
    hint = (  #530 (line in Coconut source)
        "an action of the monad inside a transformer needs lift or liftIO"  #531 (line in Coconut source)
        if (defines)(resolved, "__bind__")  #532 (line in Coconut source)
        else (  #533 (line in Coconut source)
            "to make a plain value into an action, use pure(value); if it's the result of an await, await binds "  #534 (line in Coconut source)
            + "tighter than any operator, so put parentheses around all of the action, as in await (m `catch` f)"))  #535 (line in Coconut source)
    raise TypeError(  #538 (line in Coconut source)
        f"expected an action of {type(example).__name__}, but got {resolved!r} ({hint})")  #539 (line in Coconut source)


# Functor:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asActionOf)  #525 (line in Coconut source)


_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #546 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #546 (line in Coconut source)
class SupportsFmap(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #546 (line in Coconut source)
    """Anything with an __fmap__ method."""  #547 (line in Coconut source)
    def __fmap__(self, func: _coconut_typevar_F_0, /) -> _coconut_typevar_R_0:  #548 (line in Coconut source)
        return bot  #548 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #548 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #548 (line in Coconut source)

if TYPE_CHECKING:  #551 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #551 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #551 (line in Coconut source)
    _coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #551 (line in Coconut source)
    _coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #551 (line in Coconut source)
    @_coconut.typing.overload  #551 (line in Coconut source)
    @_coconut_tco  #551 (line in Coconut source)
    def fmap(func: _coconut_typevar_F_1, obj: SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #551 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #551 (line in Coconut source)

        # (for a func like Just whose own type variables pyright can't solve in the overload above)
        if _coconut.bool():  #566 (line in Coconut source)
            raise _coconut.NotImplementedError  #566 (line in Coconut source)
        if _coconut.bool():  #567 (line in Coconut source)
            _coconut_case_obj_0 = _coconut_sentinel  #567 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #567 (line in Coconut source)
                raise _coconut.NotImplementedError  #567 (line in Coconut source)
        if _coconut.bool():  #570 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut_case_obj_1 = _coconut_sentinel  #570 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #570 (line in Coconut source)
        _coconut_case_item_9 = obj  #571 (line in Coconut source)
        if _coconut.bool():  #571 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_sentinel  #571 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #574 (line in Coconut source)
        # (what a dict's keys(), values(), and items() give can't be made from anything else)
        _coconut_case_instance_1 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_1):  #576 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut_case_obj_3 = _coconut_sentinel  #576 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #576 (line in Coconut source)
        # (Coconut's fmap maps a Mapping's items and rebuilds it; Haskell's maps its values)
        _coconut_case_instance_2 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_2):  #578 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut_case_obj_4 = _coconut_sentinel  #578 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #581 (line in Coconut source)
                raise _coconut.NotImplementedError  #581 (line in Coconut source)
        raise _coconut.NotImplementedError  #583 (line in Coconut source)
    @_coconut.typing.overload  #551 (line in Coconut source)
    @_coconut_tco  #551 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #551 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #551 (line in Coconut source)

        if _coconut.bool():  #566 (line in Coconut source)
            raise _coconut.NotImplementedError  #566 (line in Coconut source)
        if _coconut.bool():  #567 (line in Coconut source)
            _coconut_case_obj_0 = _coconut_sentinel  #567 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #567 (line in Coconut source)
                raise _coconut.NotImplementedError  #567 (line in Coconut source)
        if _coconut.bool():  #570 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut_case_obj_1 = _coconut_sentinel  #570 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #570 (line in Coconut source)
        _coconut_case_item_10 = obj  #571 (line in Coconut source)
        if _coconut.bool():  #571 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_sentinel  #571 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #574 (line in Coconut source)

        _coconut_case_instance_3 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_3):  #576 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut_case_obj_3 = _coconut_sentinel  #576 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #576 (line in Coconut source)

        _coconut_case_instance_4 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_4):  #578 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut_case_obj_4 = _coconut_sentinel  #578 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #581 (line in Coconut source)
                raise _coconut.NotImplementedError  #581 (line in Coconut source)
        raise _coconut.NotImplementedError  #583 (line in Coconut source)
    @_coconut.typing.overload  #551 (line in Coconut source)
    @_coconut_tco  #551 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: _coconut.typing.Sequence[_coconut_typevar_A_3]) -> _coconut.typing.Sequence[_coconut_typevar_B_0]:  #551 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #551 (line in Coconut source)

        if _coconut.bool():  #566 (line in Coconut source)
            raise _coconut.NotImplementedError  #566 (line in Coconut source)
        if _coconut.bool():  #567 (line in Coconut source)
            _coconut_case_obj_0 = obj  #567 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #567 (line in Coconut source)
                raise _coconut.NotImplementedError  #567 (line in Coconut source)
        if _coconut.bool():  #570 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut_case_obj_1 = obj  #570 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #570 (line in Coconut source)
        _coconut_case_item_11 = obj  #571 (line in Coconut source)
        if _coconut.bool():  #571 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_case_item_11  #574 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #574 (line in Coconut source)

        _coconut_case_instance_5 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_5):  #576 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut_case_obj_3 = obj  #576 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #576 (line in Coconut source)

        _coconut_case_instance_6 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_6):  #578 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut_case_obj_4 = obj  #581 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #581 (line in Coconut source)
                raise _coconut.NotImplementedError  #581 (line in Coconut source)
        raise _coconut.NotImplementedError  #583 (line in Coconut source)
    @_coconut.typing.overload  #551 (line in Coconut source)
    @_coconut_tco  #551 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[str], str], obj: str) -> str:  #551 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #551 (line in Coconut source)

        if _coconut.bool():  #566 (line in Coconut source)
            raise _coconut.NotImplementedError  #566 (line in Coconut source)
        if _coconut.bool():  #567 (line in Coconut source)
            _coconut_case_obj_0 = obj  #567 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #567 (line in Coconut source)
                raise _coconut.NotImplementedError  #567 (line in Coconut source)
        if _coconut.bool():  #570 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(str, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut_case_obj_1 = obj  #570 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #570 (line in Coconut source)
        _coconut_case_item_12 = obj  #571 (line in Coconut source)
        if _coconut.bool():  #571 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(str, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_case_item_12  #574 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #574 (line in Coconut source)

        _coconut_case_instance_7 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_7):  #576 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(str, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut_case_obj_3 = obj  #576 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #576 (line in Coconut source)

        _coconut_case_instance_8 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_8):  #578 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(str, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut_case_obj_4 = obj  #581 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #581 (line in Coconut source)
                raise _coconut.NotImplementedError  #581 (line in Coconut source)
        raise _coconut.NotImplementedError  #583 (line in Coconut source)
    @_coconut.typing.overload  #551 (line in Coconut source)
    @_coconut_tco  #551 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: T.Tuple[_coconut_typevar_A_3, ...]) -> T.Tuple[_coconut_typevar_B_0, ...]:  #551 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #551 (line in Coconut source)

        if _coconut.bool():  #566 (line in Coconut source)
            raise _coconut.NotImplementedError  #566 (line in Coconut source)
        if _coconut.bool():  #567 (line in Coconut source)
            _coconut_case_obj_0 = _coconut_sentinel  #567 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #567 (line in Coconut source)
                raise _coconut.NotImplementedError  #567 (line in Coconut source)
        if _coconut.bool():  #570 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut_case_obj_1 = _coconut_sentinel  #570 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #570 (line in Coconut source)
        _coconut_case_item_13 = obj  #571 (line in Coconut source)
        if _coconut.bool():  #571 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_sentinel  #571 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #574 (line in Coconut source)

        _coconut_case_instance_9 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_9):  #576 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut_case_obj_3 = _coconut_sentinel  #576 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #576 (line in Coconut source)

        _coconut_case_instance_10 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_10):  #578 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut_case_obj_4 = _coconut_sentinel  #578 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #581 (line in Coconut source)
                raise _coconut.NotImplementedError  #581 (line in Coconut source)
        raise _coconut.NotImplementedError  #583 (line in Coconut source)
    @_coconut.typing.overload  #551 (line in Coconut source)
    @_coconut_tco  #551 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> _coconut.typing.Iterable[_coconut_typevar_B_0]:  #551 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #551 (line in Coconut source)

        if _coconut.bool():  #566 (line in Coconut source)
            raise _coconut.NotImplementedError  #566 (line in Coconut source)
        if _coconut.bool():  #567 (line in Coconut source)
            _coconut_case_obj_0 = obj  #567 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #567 (line in Coconut source)
                raise _coconut.NotImplementedError  #567 (line in Coconut source)
        if _coconut.bool():  #570 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut_case_obj_1 = obj  #570 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #570 (line in Coconut source)
        _coconut_case_item_14 = obj  #571 (line in Coconut source)
        if _coconut.bool():  #571 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_case_item_14  #574 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #574 (line in Coconut source)

        _coconut_case_instance_11 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_11):  #576 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut_case_obj_3 = obj  #576 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #576 (line in Coconut source)

        _coconut_case_instance_12 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_12):  #578 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut_case_obj_4 = obj  #581 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #581 (line in Coconut source)
                raise _coconut.NotImplementedError  #581 (line in Coconut source)
        raise _coconut.NotImplementedError  #583 (line in Coconut source)
    @_coconut.typing.overload  #551 (line in Coconut source)
    @_coconut_tco  #551 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], obj: _coconut.typing.Callable[..., _coconut_typevar_A_3]) -> _coconut.typing.Callable[..., _coconut_typevar_B_0]:  #551 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #551 (line in Coconut source)

        if _coconut.bool():  #566 (line in Coconut source)
            raise _coconut.NotImplementedError  #566 (line in Coconut source)
        if _coconut.bool():  #567 (line in Coconut source)
            _coconut_case_obj_0 = obj  #567 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #567 (line in Coconut source)
                raise _coconut.NotImplementedError  #567 (line in Coconut source)
        if _coconut.bool():  #570 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut_case_obj_1 = obj  #570 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #570 (line in Coconut source)
        _coconut_case_item_15 = obj  #571 (line in Coconut source)
        if _coconut.bool():  #571 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_case_item_15  #574 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #574 (line in Coconut source)

        _coconut_case_instance_13 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_13):  #576 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut_case_obj_3 = obj  #576 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #576 (line in Coconut source)

        _coconut_case_instance_14 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_14):  #578 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut_case_obj_4 = obj  #581 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #581 (line in Coconut source)
                raise _coconut.NotImplementedError  #581 (line in Coconut source)
        raise _coconut.NotImplementedError  #583 (line in Coconut source)
    @_coconut.typing.overload  #551 (line in Coconut source)
    @_coconut_tco  #551 (line in Coconut source)
    def fmap(func: T.Any, obj: T.Any) -> T.Any:  #551 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #551 (line in Coconut source)

        _coconut_case_item_16 = obj  #566 (line in Coconut source)
        if _coconut.bool():  #566 (line in Coconut source)
            raise _coconut.NotImplementedError  #566 (line in Coconut source)
        _coconut_case_item_17 = obj  #567 (line in Coconut source)
        if _coconut.bool():  #567 (line in Coconut source)
            _coconut_case_obj_0 = _coconut_sentinel  #567 (line in Coconut source)
            _coconut_case_func_0 = func  #567 (line in Coconut source)
            if not (defines)(_coconut_case_obj_0, "__fmap__"):  #567 (line in Coconut source)
                raise _coconut.NotImplementedError  #567 (line in Coconut source)
        _coconut_case_item_18 = obj  #570 (line in Coconut source)
        if _coconut.bool():  #570 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.typing.cast(str, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.typing.cast(bytes, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.typing.cast(bytearray, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), str) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytes) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytes, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), bytearray) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(bytearray, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #570 (line in Coconut source)
            _coconut_case_obj_1 = _coconut_sentinel  #570 (line in Coconut source)
            return rebuild(_coconut_case_obj_1, map(func, _coconut_case_obj_1))  #570 (line in Coconut source)
        _coconut_case_item_19 = obj  #571 (line in Coconut source)
        if _coconut.bool():  #571 (line in Coconut source)
            _coconut.match_must_fit(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Any, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.typing.cast(int, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.typing.cast(float, None))) and (_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.instance_of(complex, _coconut.typing.cast(complex, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(str, None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), None) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), int) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(int, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), float) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(float, None)), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)) or _coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), complex) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(complex, _coconut.typing.cast(complex, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #571 (line in Coconut source)
            _coconut_case_obj_2 = _coconut_sentinel  #571 (line in Coconut source)
            return noInstance("Functor", _coconut_case_obj_2)  #574 (line in Coconut source)

        _coconut_case_instance_15 = _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
        if _coconut.is_instance(obj, _coconut_case_instance_15):  #576 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _MappingView) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_MappingView, _coconut.typing.cast(_MappingView, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #576 (line in Coconut source)
            _coconut_case_obj_3 = _coconut_sentinel  #576 (line in Coconut source)
            return list(map(func, _coconut_case_obj_3))  #576 (line in Coconut source)

        _coconut_case_item_20 = obj  #578 (line in Coconut source)
        _coconut_case_instance_16 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
        if _coconut.bool():  #578 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(SupportsFmap[_coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_0], _coconut_typevar_R_1], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(str, None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(str, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_3, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Iterable[_coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)), _Mapping) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))), _coconut.typing.cast(_coconut.typing.Callable[..., _coconut_typevar_A_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #578 (line in Coconut source)
            _coconut_case_obj_4 = _coconut_sentinel  #578 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_20, _coconut_case_instance_16)  #581 (line in Coconut source)
            _coconut_case_func_1 = func  #581 (line in Coconut source)
            if not (defines)(_coconut_case_obj_4, "__fmap__"):  #581 (line in Coconut source)
                raise _coconut.NotImplementedError  #581 (line in Coconut source)
        raise _coconut.NotImplementedError  #583 (line in Coconut source)
    @_coconut_tco  #551 (line in Coconut source)
    def fmap(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #551 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #551 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #551 (line in Coconut source)
else:  #551 (line in Coconut source)
    @_coconut_tco  #551 (line in Coconut source)
    @_coconut_match_params(('0 func, obj', '1 _coconut_match_arg_0, obj'))  #551 (line in Coconut source)
    def fmap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #551 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #551 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #551 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #551 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #551 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #551 (line in Coconut source)
        if not _coconut_match_check_7:  #566 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #566 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #566 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #566 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #566 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_45  #566 (line in Coconut source)
                if (declares)(_coconut_match_temp_46, "__fmap__"):  #566 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_46  #566 (line in Coconut source)
                    if not _coconut_match_kwargs:  #566 (line in Coconut source)
                        _coconut_match_check_7 = True  #566 (line in Coconut source)
            if _coconut_match_check_7:  #566 (line in Coconut source)
                func = _coconut_match_set_name_func  #566 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #566 (line in Coconut source)

                return _coconut_tail_call_of(method(obj, "__fmap__"))(func)  #566 (line in Coconut source)

        if not _coconut_match_check_7:  #567 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #567 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #567 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #567 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #567 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_47  #567 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_48):  #567 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_48  #567 (line in Coconut source)
                    if not _coconut_match_kwargs:  #567 (line in Coconut source)
                        _coconut_match_check_7 = True  #567 (line in Coconut source)
            if _coconut_match_check_7:  #567 (line in Coconut source)
                func = _coconut_match_set_name_func  #567 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #567 (line in Coconut source)
                if not (defines)(obj, "__fmap__"):  #567 (line in Coconut source)
                    # (a String is a list of Chars, so this gives back a str only for Char results,
                    return _coconut_forward_compose(obj, func)  #567 (line in Coconut source)

                #  where Coconut's fmap would join longer strs or raise on anything else)
                else:  #567 (line in Coconut source)
                    _coconut_match_check_7 = False  #567 (line in Coconut source)

        if not _coconut_match_check_7:  #570 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #570 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #570 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #570 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #570 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_49  #570 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_50, (str, bytes, bytearray)):  #570 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_50  #570 (line in Coconut source)
                    if not _coconut_match_kwargs:  #570 (line in Coconut source)
                        _coconut_match_check_7 = True  #570 (line in Coconut source)
            if _coconut_match_check_7:  #570 (line in Coconut source)
                func = _coconut_match_set_name_func  #570 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #570 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(obj, map(func, obj))  #570 (line in Coconut source)

        if not _coconut_match_check_7:  #571 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #571 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #571 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #571 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_51  #571 (line in Coconut source)
                if not _coconut_match_kwargs:  #571 (line in Coconut source)
                    _coconut_match_check_7 = True  #571 (line in Coconut source)
            if _coconut_match_check_7:  #571 (line in Coconut source)
                _coconut_match_check_7 = False  #571 (line in Coconut source)
                if not _coconut_match_check_7:  #571 (line in Coconut source)
                    if _coconut_match_temp_51 is None:  #571 (line in Coconut source)
                        _coconut_match_check_7 = True  #571 (line in Coconut source)

                if not _coconut_match_check_7:  #571 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_51, (int, float, complex)):  #571 (line in Coconut source)
                        _coconut_match_check_7 = True  #571 (line in Coconut source)

            if _coconut_match_check_7:  #571 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #571 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Functor", obj)  #574 (line in Coconut source)


        if not _coconut_match_check_7:  #576 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #576 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #576 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #576 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #576 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_52  #576 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_53, _MappingView):  #576 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_53  #576 (line in Coconut source)
                    if not _coconut_match_kwargs:  #576 (line in Coconut source)
                        _coconut_match_check_7 = True  #576 (line in Coconut source)
            if _coconut_match_check_7:  #576 (line in Coconut source)
                func = _coconut_match_set_name_func  #576 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #576 (line in Coconut source)

                return list(map(func, obj))  #576 (line in Coconut source)


        if not _coconut_match_check_7:  #578 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #578 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #578 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #578 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #578 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_54  #578 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_55, _Mapping):  #578 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_55  #578 (line in Coconut source)
                    if not _coconut_match_kwargs:  #578 (line in Coconut source)
                        _coconut_match_check_7 = True  #578 (line in Coconut source)
            if _coconut_match_check_7:  #578 (line in Coconut source)
                func = _coconut_match_set_name_func  #578 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #578 (line in Coconut source)
                if not (defines)(obj, "__fmap__"):  #581 (line in Coconut source)

                    if TYPE_CHECKING:  #578 (line in Coconut source)
                        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #582 (line in Coconut source)
                    else:  #578 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #578 (line in Coconut source)
                        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #578 (line in Coconut source)
                            if TYPE_CHECKING:  #578 (line in Coconut source)
                                _coconut_match_set_name_k = _coconut.unmatched  #578 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut.unmatched  #578 (line in Coconut source)
                                k = _coconut.unmatched  #582 (line in Coconut source)
                                v = _coconut.unmatched  #582 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #582 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #578 (line in Coconut source)
                            if not (_coconut_match_args_len == 1):  #578 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((k, v))', _coconut_match_args, _coconut_match_kwargs)  #578 (line in Coconut source)
                            _coconut_match_temp_56 = _coconut_match_args[0]  #578 (line in Coconut source)
                            if not (((_coconut.isinstance(_coconut_match_temp_56, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_56, _coconut.list) or _coconut.isinstance(_coconut_match_temp_56, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_56, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_56) == 2)):  #578 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((k, v))', _coconut_match_args, _coconut_match_kwargs)  #578 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_match_temp_56[0]  #578 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_56[1]  #578 (line in Coconut source)
                            if _coconut_match_kwargs:  #578 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((k, v))', _coconut_match_args, _coconut_match_kwargs)  #578 (line in Coconut source)
                            k = _coconut_match_set_name_k  #578 (line in Coconut source)
                            v = _coconut_match_set_name_v  #578 (line in Coconut source)
                            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_56, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_56, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_56, _coconut.str_like_types)):  #578 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((k, v))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #578 (line in Coconut source)
                            return (k, func(v))  #582 (line in Coconut source)

                    return _coconut_tail_call_of(_builtin_fmap)((((lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), obj)  #582 (line in Coconut source)
                else:  #578 (line in Coconut source)
                    _coconut_match_check_7 = False  #578 (line in Coconut source)

        if not _coconut_match_check_7:  #583 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #583 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("obj" in _coconut_match_kwargs)):  #583 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #583 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("obj")  #583 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_57  #583 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_58  #583 (line in Coconut source)
                if not _coconut_match_kwargs:  #583 (line in Coconut source)
                    _coconut_match_check_7 = True  #583 (line in Coconut source)
            if _coconut_match_check_7:  #583 (line in Coconut source)
                func = _coconut_match_set_name_func  #583 (line in Coconut source)
                obj = _coconut_match_set_name_obj  #583 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_fmap)(func, obj)  #583 (line in Coconut source)



        if _coconut_match_check_7 is False:  #551 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\fmap[A, B, R, F]', _coconut_match_args, _coconut_match_kwargs)  #551 (line in Coconut source)




@_coconut_tco  #586 (line in Coconut source)
def fmapConst(x: T.Any, obj: T.Any) -> T.Any:  #586 (line in Coconut source)
    """
    fmapConst :: Functor f => a -> f b -> f a
    fmapConst = (<$)
    """  #590 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(const(x), obj)  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConst)  #586 (line in Coconut source)


@_coconut_tco  #594 (line in Coconut source)
def fmapFlipped(obj: T.Any, func: T.Any) -> T.Any:  #594 (line in Coconut source)
    """
    import Data.Functor
    fmapFlipped :: Functor f => f a -> (a -> b) -> f b
    fmapFlipped = (<&>)
    """  #599 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, obj)  #600 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapFlipped)  #594 (line in Coconut source)


@_coconut_tco  #603 (line in Coconut source)
def fmapConstFlipped(obj: T.Any, x: T.Any) -> T.Any:  #603 (line in Coconut source)
    """
    import Data.Functor
    fmapConstFlipped :: Functor f => f a -> b -> f b
    fmapConstFlipped = ($>)
    """  #608 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)(x, obj)  #609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConstFlipped)  #603 (line in Coconut source)


@_coconut_tco  #612 (line in Coconut source)
def void(obj: T.Any) -> T.Any:  #612 (line in Coconut source)
    """
    import Data.Functor
    void :: Functor f => f a -> f ()
    """  #616 (line in Coconut source)
    return _coconut_tail_call_of(fmapConst)((), obj)  #617 (line in Coconut source)


# Applicative:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(void)  #612 (line in Coconut source)


@_coconut_tco  #623 (line in Coconut source)
def ap(fs: T.Any, xs: T.Any) -> T.Any:  #623 (line in Coconut source)
    """
    ap :: Applicative f => f (a -> b) -> f a -> f b
    ap = (<*>)
    -- ap is overridden by the __ap__ method;
    --  the default implementation uses bind and fmap
    """  #629 (line in Coconut source)
    if (_coconut.isinstance)(fs, Generalizable) and (defines)(fs, "__ap__"):  #630 (line in Coconut source)
        return _coconut_tail_call_of(method(fs, "__ap__"))(xs)  #631 (line in Coconut source)
    if (_coconut.isinstance)(fs, Generalizable) or (_coconut.isinstance)(xs, Generalizable):  #632 (line in Coconut source)
        # (a placeholder shouldn't resolve to these, since the result might be in a transformer)
        return _coconut_tail_call_of((bind))(fs, (lambda f: fmap(f, xs)))  #634 (line in Coconut source)
    resolved_fs = (asTypeOf)(fs, xs)  #635 (line in Coconut source)
    resolved_xs = (asTypeOf)(xs, resolved_fs)  #636 (line in Coconut source)
    if (defines)(resolved_fs, "__ap__"):  #637 (line in Coconut source)
        return _coconut_tail_call_of(method(resolved_fs, "__ap__"))(resolved_xs)  #638 (line in Coconut source)
    return _coconut_tail_call_of((bind))(resolved_fs, (lambda f: fmap(f, resolved_xs)))  #639 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ap)  #623 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #642 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #642 (line in Coconut source)

@_coconut_tco  #645 (line in Coconut source)
def liftA(func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_1], xs: T.Any) -> T.Any:  #642 (line in Coconut source)
    """
    liftA :: Applicative f => (a -> b) -> f a -> f b
    """  #645 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, xs)  #646 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA)  #642 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #649 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #649 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #649 (line in Coconut source)

@_coconut_tco  #653 (line in Coconut source)
def liftA2(func: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_B_2], _coconut_typevar_C_0], xs: T.Any, ys: T.Any) -> T.Any:  #649 (line in Coconut source)
    """
    liftA2 :: Applicative f => (a -> b -> c) -> f a -> f b -> f c
    -- func should be a two-argument (uncurried) function
    """  #653 (line in Coconut source)
    return _coconut_tail_call_of((ap))(fmap(_coconut_partial(_coconut_partial, func), xs), ys)  #654 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA2)  #649 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #657 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #657 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #657 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #657 (line in Coconut source)

@_coconut_tco  #660 (line in Coconut source)
def liftA3(func: _coconut.typing.Callable[[_coconut_typevar_A_6, _coconut_typevar_B_3, _coconut_typevar_C_1], _coconut_typevar_D_0], xs: T.Any, ys: T.Any, zs: T.Any) -> T.Any:  #657 (line in Coconut source)
    """
    liftA3 :: Applicative f => (a -> b -> c -> d) -> f a -> f b -> f c -> f d
    """  #660 (line in Coconut source)
    return _coconut_tail_call_of((ap))((ap)(fmap(lambda x: lambda y: lambda z: func(x, y, z), xs), ys), zs)  #661 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA3)  #657 (line in Coconut source)


@_coconut_tco  #664 (line in Coconut source)
def seqAr(xs: T.Any, ys: T.Any) -> T.Any:  #664 (line in Coconut source)
    """
    seqAr :: Applicative f => f a -> f b -> f b
    seqAr = (*>)
    """  #668 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda _, y: y, xs, ys)  #669 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAr)  #664 (line in Coconut source)


@_coconut_tco  #672 (line in Coconut source)
def seqAl(xs: T.Any, ys: T.Any) -> T.Any:  #672 (line in Coconut source)
    """
    seqAl :: Applicative f => f a -> f b -> f a
    seqAl = (<*)
    """  #676 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(lambda x, _: x, xs, ys)  #677 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAl)  #672 (line in Coconut source)


@_coconut_tco  #680 (line in Coconut source)
def _apply_to(x: T.Any, f: T.Any) -> T.Any:  #680 (line in Coconut source)
    return _coconut_tail_call_of(f)(x)  #680 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_to)  #680 (line in Coconut source)


@_coconut_tco  #683 (line in Coconut source)
def apFlipped(xs: T.Any, fs: T.Any) -> T.Any:  #683 (line in Coconut source)
    """
    apFlipped :: Applicative f => f a -> f (a -> b) -> f b
    apFlipped = (<**>)
    """  #687 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(_apply_to, xs, fs)  #688 (line in Coconut source)


# Monad:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apFlipped)  #683 (line in Coconut source)


_coconut_typevar_F_2 = _coconut.typing.TypeVar("_coconut_typevar_F_2", infer_variance=True)  #694 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #694 (line in Coconut source)
class SupportsBind(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_2, _coconut_typevar_R_2]):  #694 (line in Coconut source)
    """Anything with a __bind__ method."""  #695 (line in Coconut source)
    def __bind__(self, func: _coconut_typevar_F_2, /) -> _coconut_typevar_R_2:  #696 (line in Coconut source)
        return bot  #696 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #696 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #696 (line in Coconut source)

def _flat_items(m: T.Any, func: T.Any) -> T.Iterator[T.Any]:  #699 (line in Coconut source)
    return (y for x in m for y in (_foldable_items)(((asTypeOf)(func(x), m))))  #700 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat_items)  #699 (line in Coconut source)


@_coconut_tco  #703 (line in Coconut source)
def _foldable_items(xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #703 (line in Coconut source)
    if (defines)(xs, "__toList__"):  #704 (line in Coconut source)
        return _coconut_tail_call_of(method(xs, "__toList__"))()  #704 (line in Coconut source)
    return xs  #704 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_foldable_items)  #703 (line in Coconut source)


def _resolving(func: T.Any, m: T.Any) -> T.Any:  #707 (line in Coconut source)
    """func, with the placeholders that it returns resolved against m (a lambda is quicker to make than a composition)."""  #708 (line in Coconut source)
    return lambda x: (asTypeOf)(func(x), m)  #709 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolving)  #707 (line in Coconut source)


if TYPE_CHECKING:  #712 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #712 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #712 (line in Coconut source)
    _coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #712 (line in Coconut source)
    _coconut_typevar_F_3 = _coconut.typing.TypeVar("_coconut_typevar_F_3", infer_variance=True)  #712 (line in Coconut source)
    @_coconut.typing.overload  #712 (line in Coconut source)
    @_coconut_tco  #712 (line in Coconut source)
    def bind(m: SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], func: _coconut_typevar_F_3) -> _coconut_typevar_R_3:  #712 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #712 (line in Coconut source)

        _coconut_case_instance_17 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #724 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_17):  #724 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Polymorphic) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #724 (line in Coconut source)
            _coconut_case_m_2 = m  #727 (line in Coconut source)
            if (defines)(_coconut_case_m_2, "__bind__"):  #727 (line in Coconut source)
                raise _coconut.NotImplementedError  #727 (line in Coconut source)
        _coconut_case_instance_18 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_18):  #731 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
            _coconut_case_m_3 = _coconut_sentinel  #731 (line in Coconut source)
            return _coconut_case_m_3.__bind__(func)  #731 (line in Coconut source)
        # (the other cases resolve func's placeholders, like pure(x), against m)
        if _coconut.bool():  #733 (line in Coconut source)
            raise _coconut.NotImplementedError  #733 (line in Coconut source)
        if _coconut.bool():  #734 (line in Coconut source)
            raise _coconut.NotImplementedError  #734 (line in Coconut source)
        if _coconut.bool():  #737 (line in Coconut source)
            raise _coconut.NotImplementedError  #737 (line in Coconut source)
        if _coconut.bool():  #738 (line in Coconut source)
            raise _coconut.NotImplementedError  #738 (line in Coconut source)
        _coconut_case_instance_19 = _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #739 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_19):  #739 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #739 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #739 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #739 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #739 (line in Coconut source)
            _coconut_case_m_4 = _coconut_sentinel  #739 (line in Coconut source)
            return _flat_items(_coconut_case_m_4, func)  #739 (line in Coconut source)
        _coconut_case_instance_20 = _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #740 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_20):  #740 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #740 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #740 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #740 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #740 (line in Coconut source)
            _coconut_case_m_5 = _coconut_sentinel  #740 (line in Coconut source)
            return rebuild(_coconut_case_m_5, _flat_items(_coconut_case_m_5, func))  #740 (line in Coconut source)
        raise _coconut.NotImplementedError  #741 (line in Coconut source)
    @_coconut.typing.overload  #712 (line in Coconut source)
    @_coconut_tco  #712 (line in Coconut source)
    def bind(m: _coconut.typing.Sequence[_coconut_typevar_A_7], func: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut.typing.Sequence[_coconut_typevar_B_4]]) -> _coconut.typing.Sequence[_coconut_typevar_B_4]:  #712 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #712 (line in Coconut source)

        _coconut_case_instance_21 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #724 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_21):  #724 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Polymorphic) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #724 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Polymorphic) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #724 (line in Coconut source)
            _coconut_case_m_2 = m  #727 (line in Coconut source)
            if (defines)(_coconut_case_m_2, "__bind__"):  #727 (line in Coconut source)
                raise _coconut.NotImplementedError  #727 (line in Coconut source)
        _coconut_case_instance_22 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_22):  #731 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Generalizable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
            _coconut_case_m_3 = m  #731 (line in Coconut source)
            return _coconut_case_m_3.__bind__(func)  #731 (line in Coconut source)

        if _coconut.bool():  #733 (line in Coconut source)
            raise _coconut.NotImplementedError  #733 (line in Coconut source)
        if _coconut.bool():  #734 (line in Coconut source)
            raise _coconut.NotImplementedError  #734 (line in Coconut source)
        if _coconut.bool():  #737 (line in Coconut source)
            raise _coconut.NotImplementedError  #737 (line in Coconut source)
        if _coconut.bool():  #738 (line in Coconut source)
            raise _coconut.NotImplementedError  #738 (line in Coconut source)
        _coconut_case_instance_23 = _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #739 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_23):  #739 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #739 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterator) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #739 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #739 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #739 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #739 (line in Coconut source)
            _coconut_case_m_4 = m  #739 (line in Coconut source)
            return _flat_items(_coconut_case_m_4, func)  #739 (line in Coconut source)
        _coconut_case_instance_24 = _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #740 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_24):  #740 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #740 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #740 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #740 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #740 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #740 (line in Coconut source)
            _coconut_case_m_5 = m  #740 (line in Coconut source)
            return rebuild(_coconut_case_m_5, _flat_items(_coconut_case_m_5, func))  #740 (line in Coconut source)
        raise _coconut.NotImplementedError  #741 (line in Coconut source)
    @_coconut.typing.overload  #712 (line in Coconut source)
    @_coconut_tco  #712 (line in Coconut source)
    def bind(m: T.Tuple[_coconut_typevar_A_7, ...], func: _coconut.typing.Callable[[_coconut_typevar_A_7], T.Tuple[_coconut_typevar_B_4, ...]]) -> T.Tuple[_coconut_typevar_B_4, ...]:  #712 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #712 (line in Coconut source)

        _coconut_case_instance_25 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #724 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_25):  #724 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), Polymorphic) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #724 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Polymorphic) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #724 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Polymorphic) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #724 (line in Coconut source)
            _coconut_case_m_2 = m  #727 (line in Coconut source)
            if (defines)(_coconut_case_m_2, "__bind__"):  #727 (line in Coconut source)
                raise _coconut.NotImplementedError  #727 (line in Coconut source)
        _coconut_case_instance_26 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_26):  #731 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Generalizable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Generalizable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
            _coconut_case_m_3 = _coconut_sentinel  #731 (line in Coconut source)
            return _coconut_case_m_3.__bind__(func)  #731 (line in Coconut source)

        if _coconut.bool():  #733 (line in Coconut source)
            raise _coconut.NotImplementedError  #733 (line in Coconut source)
        if _coconut.bool():  #734 (line in Coconut source)
            raise _coconut.NotImplementedError  #734 (line in Coconut source)
        if _coconut.bool():  #737 (line in Coconut source)
            raise _coconut.NotImplementedError  #737 (line in Coconut source)
        if _coconut.bool():  #738 (line in Coconut source)
            raise _coconut.NotImplementedError  #738 (line in Coconut source)
        _coconut_case_instance_27 = _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #739 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_27):  #739 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #739 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterator) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #739 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterator) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #739 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #739 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #739 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #739 (line in Coconut source)
            _coconut_case_m_4 = _coconut_sentinel  #739 (line in Coconut source)
            return _flat_items(_coconut_case_m_4, func)  #739 (line in Coconut source)
        _coconut_case_instance_28 = _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #740 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_28):  #740 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #740 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #740 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #740 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #740 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #740 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(T.Any, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #740 (line in Coconut source)
            _coconut_case_m_5 = _coconut_sentinel  #740 (line in Coconut source)
            return rebuild(_coconut_case_m_5, _flat_items(_coconut_case_m_5, func))  #740 (line in Coconut source)
        raise _coconut.NotImplementedError  #741 (line in Coconut source)
    @_coconut.typing.overload  #712 (line in Coconut source)
    @_coconut_tco  #712 (line in Coconut source)
    def bind(m: T.Any, func: T.Any) -> T.Any:  #712 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #712 (line in Coconut source)

        _coconut_case_item_21 = m  #724 (line in Coconut source)
        _coconut_case_instance_29 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #724 (line in Coconut source)
        if _coconut.bool():  #724 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Polymorphic) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #724 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Polymorphic) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #724 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Polymorphic) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #724 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), Polymorphic) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #724 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_21, _coconut_case_instance_29)  #727 (line in Coconut source)
            _coconut_case_m_2 = _coconut_case_item_21  #727 (line in Coconut source)
            _coconut_case_func_2 = func  #727 (line in Coconut source)
            if (defines)(_coconut_case_m_2, "__bind__"):  #727 (line in Coconut source)
                raise _coconut.NotImplementedError  #727 (line in Coconut source)
        _coconut_case_instance_30 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_30):  #731 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Generalizable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Generalizable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), Generalizable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), Generalizable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #731 (line in Coconut source)
            _coconut_case_m_3 = _coconut_sentinel  #731 (line in Coconut source)
            return _coconut_case_m_3.__bind__(func)  #731 (line in Coconut source)

        _coconut_case_item_22 = m  #733 (line in Coconut source)
        if _coconut.bool():  #733 (line in Coconut source)
            raise _coconut.NotImplementedError  #733 (line in Coconut source)
        _coconut_case_item_23 = m  #734 (line in Coconut source)
        if _coconut.bool():  #734 (line in Coconut source)
            raise _coconut.NotImplementedError  #734 (line in Coconut source)
        _coconut_case_item_24 = m  #737 (line in Coconut source)
        if _coconut.bool():  #737 (line in Coconut source)
            raise _coconut.NotImplementedError  #737 (line in Coconut source)
        _coconut_case_item_25 = m  #738 (line in Coconut source)
        if _coconut.bool():  #738 (line in Coconut source)
            raise _coconut.NotImplementedError  #738 (line in Coconut source)
        _coconut_case_instance_31 = _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #739 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_31):  #739 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #739 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterator) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #739 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterator) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #739 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterator) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #739 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #739 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #739 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterator) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #739 (line in Coconut source)
            _coconut_case_m_4 = _coconut_sentinel  #739 (line in Coconut source)
            return _flat_items(_coconut_case_m_4, func)  #739 (line in Coconut source)
        _coconut_case_instance_32 = _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #740 (line in Coconut source)
        if _coconut.is_instance(m, _coconut_case_instance_32):  #740 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #740 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #740 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #740 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #740 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #740 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(_coconut.typing.Sequence[_coconut_typevar_A_7], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #740 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)), _Iterable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))), _coconut.typing.cast(T.Tuple[_coconut_typevar_A_7, ...], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #740 (line in Coconut source)
            _coconut_case_m_5 = _coconut_sentinel  #740 (line in Coconut source)
            return rebuild(_coconut_case_m_5, _flat_items(_coconut_case_m_5, func))  #740 (line in Coconut source)
        raise _coconut.NotImplementedError  #741 (line in Coconut source)
    @_coconut_tco  #712 (line in Coconut source)
    def bind(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #712 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #712 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #712 (line in Coconut source)
else:  #712 (line in Coconut source)
    @_coconut_tco  #712 (line in Coconut source)
    @_coconut_match_params('0 m, func')  #712 (line in Coconut source)
    def bind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #712 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #712 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #712 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #712 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #712 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #712 (line in Coconut source)
        if not _coconut_match_check_8:  #724 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #724 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #724 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #724 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #724 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_59, Polymorphic):  #724 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_59  #724 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_60  #724 (line in Coconut source)
                    if not _coconut_match_kwargs:  #724 (line in Coconut source)
                        _coconut_match_check_8 = True  #724 (line in Coconut source)
            if _coconut_match_check_8:  #724 (line in Coconut source)
                m = _coconut_match_set_name_m  #724 (line in Coconut source)
                func = _coconut_match_set_name_func  #724 (line in Coconut source)
                if (defines)(m, "__bind__"):  #727 (line in Coconut source)
                    # (these resolve func's placeholders themselves, since func might return an
                    return _coconut_tail_call_of(method(m, "__bind__"))(func)  #728 (line in Coconut source)

                #  action of a monad transformer)
                else:  #727 (line in Coconut source)
                    _coconut_match_check_8 = False  #724 (line in Coconut source)

        if not _coconut_match_check_8:  #731 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #731 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #731 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #731 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #731 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_61, Generalizable):  #731 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_61  #731 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_62  #731 (line in Coconut source)
                    if not _coconut_match_kwargs:  #731 (line in Coconut source)
                        _coconut_match_check_8 = True  #731 (line in Coconut source)
            if _coconut_match_check_8:  #731 (line in Coconut source)
                m = _coconut_match_set_name_m  #731 (line in Coconut source)
                func = _coconut_match_set_name_func  #731 (line in Coconut source)

                return _coconut_tail_call_of(m.__bind__)(func)  #731 (line in Coconut source)


        if not _coconut_match_check_8:  #733 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #733 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #733 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #733 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #733 (line in Coconut source)
                if (defines)(_coconut_match_temp_63, "__bind__"):  #733 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_63  #733 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_64  #733 (line in Coconut source)
                    if not _coconut_match_kwargs:  #733 (line in Coconut source)
                        _coconut_match_check_8 = True  #733 (line in Coconut source)
            if _coconut_match_check_8:  #733 (line in Coconut source)
                m = _coconut_match_set_name_m  #733 (line in Coconut source)
                func = _coconut_match_set_name_func  #733 (line in Coconut source)

                return _coconut_tail_call_of(method(m, "__bind__"))(_resolving(func, m))  #733 (line in Coconut source)

        if not _coconut_match_check_8:  #734 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #734 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #734 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #734 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #734 (line in Coconut source)
                if (defines)(_coconut_match_temp_65, "__join__"):  #734 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_65  #734 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_66  #734 (line in Coconut source)
                    if not _coconut_match_kwargs:  #734 (line in Coconut source)
                        _coconut_match_check_8 = True  #734 (line in Coconut source)
            if _coconut_match_check_8:  #734 (line in Coconut source)
                m = _coconut_match_set_name_m  #734 (line in Coconut source)
                func = _coconut_match_set_name_func  #734 (line in Coconut source)

                return _coconut_tail_call_of(method(  #734 (line in Coconut source)
                    fmap(_resolving(func, m), m), "__join__")  #735 (line in Coconut source)
                    )()  #736 (line in Coconut source)

        if not _coconut_match_check_8:  #737 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #737 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #737 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #737 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #737 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_67):  #737 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_67  #737 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_68  #737 (line in Coconut source)
                    if not _coconut_match_kwargs:  #737 (line in Coconut source)
                        _coconut_match_check_8 = True  #737 (line in Coconut source)
            if _coconut_match_check_8:  #737 (line in Coconut source)
                m = _coconut_match_set_name_m  #737 (line in Coconut source)
                func = _coconut_match_set_name_func  #737 (line in Coconut source)

                return _coconut_tail_call_of(m.and_then)(_resolving(func, m))  #737 (line in Coconut source)

        if not _coconut_match_check_8:  #738 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #738 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #738 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #738 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #738 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_69):  #738 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_69  #738 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_70  #738 (line in Coconut source)
                    if not _coconut_match_kwargs:  #738 (line in Coconut source)
                        _coconut_match_check_8 = True  #738 (line in Coconut source)
            if _coconut_match_check_8:  #738 (line in Coconut source)
                m = _coconut_match_set_name_m  #738 (line in Coconut source)
                func = _coconut_match_set_name_func  #738 (line in Coconut source)

                return lambda r: func(m(r))(r)  #738 (line in Coconut source)

        if not _coconut_match_check_8:  #739 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #739 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #739 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #739 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #739 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_71, _Iterator):  #739 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_71  #739 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_72  #739 (line in Coconut source)
                    if not _coconut_match_kwargs:  #739 (line in Coconut source)
                        _coconut_match_check_8 = True  #739 (line in Coconut source)
            if _coconut_match_check_8:  #739 (line in Coconut source)
                m = _coconut_match_set_name_m  #739 (line in Coconut source)
                func = _coconut_match_set_name_func  #739 (line in Coconut source)

                return _coconut_tail_call_of(_flat_items)(m, func)  #739 (line in Coconut source)

        if not _coconut_match_check_8:  #740 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #740 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #740 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #740 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #740 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_73, _Iterable):  #740 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_73  #740 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_74  #740 (line in Coconut source)
                    if not _coconut_match_kwargs:  #740 (line in Coconut source)
                        _coconut_match_check_8 = True  #740 (line in Coconut source)
            if _coconut_match_check_8:  #740 (line in Coconut source)
                m = _coconut_match_set_name_m  #740 (line in Coconut source)
                func = _coconut_match_set_name_func  #740 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(m, _flat_items(m, func))  #740 (line in Coconut source)

        if not _coconut_match_check_8:  #741 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #741 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #741 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #741 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #741 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_75  #741 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_76  #741 (line in Coconut source)
                if not _coconut_match_kwargs:  #741 (line in Coconut source)
                    _coconut_match_check_8 = True  #741 (line in Coconut source)
            if _coconut_match_check_8:  #741 (line in Coconut source)
                m = _coconut_match_set_name_m  #741 (line in Coconut source)
                func = _coconut_match_set_name_func  #741 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Monad", m)  #741 (line in Coconut source)



        if _coconut_match_check_8 is False:  #712 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bind[A, B, R, F]', _coconut_match_args, _coconut_match_kwargs)  #712 (line in Coconut source)




@_coconut_tco  #744 (line in Coconut source)
def bindFrom(func: T.Any, m: T.Any) -> T.Any:  #744 (line in Coconut source)
    """
    bindFrom :: Monad m => (a -> m b) -> m a -> m b
    bindFrom = (=<<)
    """  #748 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, func)  #749 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindFrom)  #744 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #752 (line in Coconut source)

@_coconut_tco  #756 (line in Coconut source)
def seqM(m1: T.Any, m2: _coconut_typevar_M_0) -> _coconut_typevar_M_0:  #752 (line in Coconut source)
    """
    seqM :: Monad m => m a -> m b -> m b
    seqM = (>>)
    """  #756 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda _: m2))  #757 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqM)  #752 (line in Coconut source)


@_coconut_tco  #760 (line in Coconut source)
def join(mm: T.Any) -> T.Any:  #760 (line in Coconut source)
    """
    join :: Monad m => m (m a) -> m a
    -- join is overridden by the __join__ method, if there is one,
    --  and is otherwise bind(mm, id)
    """  #765 (line in Coconut source)
    if (defines)(mm, "__join__") and not (defines)(mm, "__bind__"):  #768 (line in Coconut source)
        return _coconut_tail_call_of(method(mm, "__join__"))()  #767 (line in Coconut source)
    return _coconut_tail_call_of((bind))(mm, ident)  #769 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(join)  #760 (line in Coconut source)


def kleisli(f: T.Any, g: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #773 (line in Coconut source)
    """
    kleisli :: Monad m => (a -> m b) -> (b -> m c) -> a -> m c
    kleisli = (>=>)
    """  #777 (line in Coconut source)
    return lambda *args, **kwargs: (bind)(f(*args, **kwargs), g)  #778 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisli)  #773 (line in Coconut source)


@_coconut_tco  #781 (line in Coconut source)
def kleisliFrom(g: T.Any, f: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #781 (line in Coconut source)
    """
    kleisliFrom :: Monad m => (b -> m c) -> (a -> m b) -> a -> m c
    kleisliFrom = (<=<)
    """  #785 (line in Coconut source)
    return _coconut_tail_call_of(kleisli)(f, g)  #786 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisliFrom)  #781 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #789 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #789 (line in Coconut source)

@_coconut_tco  #792 (line in Coconut source)
def liftM(func: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_B_5], m: T.Any) -> T.Any:  #789 (line in Coconut source)
    """
    liftM :: Monad m => (a1 -> r) -> m a1 -> m r
    """  #792 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, (lambda x: pure(func(x))))  #793 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM)  #789 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #796 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #796 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #796 (line in Coconut source)

@_coconut_tco  #799 (line in Coconut source)
def liftM2(func: _coconut.typing.Callable[[_coconut_typevar_A_9, _coconut_typevar_B_6], _coconut_typevar_C_2], m1: T.Any, m2: T.Any) -> T.Any:  #796 (line in Coconut source)
    """
    liftM2 :: Monad m => (a1 -> a2 -> r) -> m a1 -> m a2 -> m r
    """  #799 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda x: (bind)(m2, (lambda y: pure(func(x, y))))))  #800 (line in Coconut source)


# Semigroup and Monoid:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM2)  #796 (line in Coconut source)


if TYPE_CHECKING:  #806 (line in Coconut source)
    @_coconut_tco  #806 (line in Coconut source)
    def _mappend(x: T.Any, y: T.Any) -> T.Any:  #806 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #806 (line in Coconut source)

        _coconut_case_x_2 = x  #809 (line in Coconut source)
        _coconut_case_y_0 = y  #809 (line in Coconut source)
        if (defines)(_coconut_case_x_2, "__mappend__"):  #809 (line in Coconut source)
            return method(_coconut_case_x_2, "__mappend__")(_coconut_case_y_0)  #809 (line in Coconut source)
        _coconut_case_instance_33 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #810 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_33):  #810 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #810 (line in Coconut source)
            return ByType("mappend", lambda example: mappend((asTypeOf)(_coconut_case_x_3, example), (asTypeOf)(y, example)))  #811 (line in Coconut source)
        if x is None:  #812 (line in Coconut source)
            return None  #812 (line in Coconut source)
        _coconut_case_item_26 = x  #813 (line in Coconut source)
        if _coconut.bool():  #813 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #813 (line in Coconut source)
            _coconut_case_y_1 = y  #813 (line in Coconut source)
            if len(_coconut_case_x_4) == len(_coconut_case_y_1):  #813 (line in Coconut source)
                return tuple(  #813 (line in Coconut source)
                    (mappend(a, b) for a, b in zip(_coconut_case_x_4, _coconut_case_y_1)))  #814 (line in Coconut source)
        _coconut_case_item_27 = x  #816 (line in Coconut source)
        if _coconut.bool():  #816 (line in Coconut source)
            raise TypeError("mappend: tuples must have the same length")  #817 (line in Coconut source)
        _coconut_case_item_28 = x  #818 (line in Coconut source)
        if _coconut.bool():  #818 (line in Coconut source)
            raise TypeError(  #819 (line in Coconut source)
                "numbers have multiple Semigroup instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #820 (line in Coconut source)
        # (a str before something that strs can be made into, as with Haskell's OverloadedStrings)
        _coconut_case_item_29 = x  #823 (line in Coconut source)
        if _coconut.bool():  #823 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #823 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_29, str)  #823 (line in Coconut source)
            _coconut_case_y_2 = y  #823 (line in Coconut source)
            if (defines)(_coconut_case_y_2, "__fromString__"):  #823 (line in Coconut source)
                return mappend(  #823 (line in Coconut source)
                    method(_coconut_case_y_2, "__fromString__")(_coconut_case_x_5), _coconut_case_y_2)  #824 (line in Coconut source)
        _coconut_case_item_30 = x  #826 (line in Coconut source)
        if _coconut.bool():  #826 (line in Coconut source)
            _coconut_case_x_6 = _coconut_case_y_3 = _coconut_sentinel  #826 (line in Coconut source)
            return _coconut_case_x_6 + _coconut_case_y_3  #826 (line in Coconut source)
        _coconut_case_item_31 = x  #827 (line in Coconut source)
        if _coconut.bool():  #827 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #827 (line in Coconut source)
            return _coconut_case_x_7 | y  #827 (line in Coconut source)
        _coconut_case_instance_34 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #828 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_34):  #828 (line in Coconut source)
            _coconut_case_x_8 = _coconut_case_y_4 = _coconut_sentinel  #828 (line in Coconut source)
            return rebuild(_coconut_case_x_8, (flatten)(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: _coconut_case_y_4.items(), lambda: _coconut_case_x_8.items()))))  #828 (line in Coconut source)
        _coconut_case_item_32 = x  #829 (line in Coconut source)
        if _coconut.bool():  #829 (line in Coconut source)
            f = g = _coconut_sentinel  #829 (line in Coconut source)
            return lambda *args, **kwargs: mappend(  #829 (line in Coconut source)
                f(*args, **kwargs), g(*args, **kwargs))  #830 (line in Coconut source)
        _coconut_case_instance_35 = _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #832 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_35):  #832 (line in Coconut source)
            _coconut_case_x_9 = _coconut_case_y_5 = _coconut_sentinel  #832 (line in Coconut source)
            return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_case_x_9), _coconut_eager_thunk(lambda: _coconut_case_y_5))))  #832 (line in Coconut source)
        # (only a data type with any number of fields, data Xs(*xs), is a list of them)
        _coconut_case_item_33 = x  #834 (line in Coconut source)
        if _coconut.bool():  #835 (line in Coconut source)
            _coconut_case_x_10 = _coconut_case_y_6 = _coconut_sentinel  #834 (line in Coconut source)
            return (safe_call(  #835 (line in Coconut source)
                _coconut_implicit_lambda(lambda _=None:  #837 (line in Coconut source)
                rebuild(_coconut_case_x_10, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_case_x_10), _coconut_eager_thunk(lambda: _coconut_case_y_6)))))))  #835 (line in Coconut source)
                .expect_error(TypeError)  #836 (line in Coconut source)
                .result_or_else(lambda _: noInstance("Semigroup", _coconut_case_x_10)))  #837 (line in Coconut source)
        _coconut_case_instance_36 = _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #839 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_36):  #839 (line in Coconut source)
            _coconut_case_x_11 = _coconut_case_y_7 = _coconut_sentinel  #839 (line in Coconut source)
            return rebuild(_coconut_case_x_11, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_case_x_11), _coconut_eager_thunk(lambda: _coconut_case_y_7)))))  #839 (line in Coconut source)
        _coconut_case_x_12 = _coconut_sentinel  #840 (line in Coconut source)
        return noInstance("Semigroup", _coconut_case_x_12)  #840 (line in Coconut source)


else:  #806 (line in Coconut source)
    @_coconut_tco  #806 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #806 (line in Coconut source)
    def _mappend(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #806 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #806 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #806 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #806 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #806 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #806 (line in Coconut source)
        if not _coconut_match_check_9:  #809 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #809 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #809 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #809 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #809 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_77  #809 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_78  #809 (line in Coconut source)
                if not _coconut_match_kwargs:  #809 (line in Coconut source)
                    _coconut_match_check_9 = True  #809 (line in Coconut source)
            if _coconut_match_check_9:  #809 (line in Coconut source)
                x = _coconut_match_set_name_x  #809 (line in Coconut source)
                y = _coconut_match_set_name_y  #809 (line in Coconut source)
                if (defines)(x, "__mappend__"):  #809 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__mappend__"))(y)  #809 (line in Coconut source)
                else:  #809 (line in Coconut source)
                    _coconut_match_check_9 = False  #809 (line in Coconut source)

        if not _coconut_match_check_9:  #810 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #810 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #810 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #810 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #810 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_79, Polymorphic):  #810 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_79  #810 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_80  #810 (line in Coconut source)
                    if not _coconut_match_kwargs:  #810 (line in Coconut source)
                        _coconut_match_check_9 = True  #810 (line in Coconut source)
            if _coconut_match_check_9:  #810 (line in Coconut source)
                x = _coconut_match_set_name_x  #810 (line in Coconut source)
                y = _coconut_match_set_name_y  #810 (line in Coconut source)

                return ByType("mappend", lambda example: mappend((asTypeOf)(x, example), (asTypeOf)(y, example)))  #811 (line in Coconut source)

        if not _coconut_match_check_9:  #812 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #812 (line in Coconut source)
            if _coconut_match_args_len == 2:  #812 (line in Coconut source)
                if _coconut_match_args[0] is None:  #812 (line in Coconut source)
                    if not _coconut_match_kwargs:  #812 (line in Coconut source)
                        _coconut_match_check_9 = True  #812 (line in Coconut source)
            if _coconut_match_check_9:  #812 (line in Coconut source)

                return None  #812 (line in Coconut source)

        if not _coconut_match_check_9:  #813 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #813 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #813 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #813 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #813 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_81):  #813 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_81  #813 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_82  #813 (line in Coconut source)
                    if not _coconut_match_kwargs:  #813 (line in Coconut source)
                        _coconut_match_check_9 = True  #813 (line in Coconut source)
            if _coconut_match_check_9:  #813 (line in Coconut source)
                x = _coconut_match_set_name_x  #813 (line in Coconut source)
                y = _coconut_match_set_name_y  #813 (line in Coconut source)
                if len(x) == len(y):  #813 (line in Coconut source)

                    return tuple(  #813 (line in Coconut source)
                        (mappend(a, b) for a, b in zip(x, y)))  #814 (line in Coconut source)
                else:  #813 (line in Coconut source)
                    _coconut_match_check_9 = False  #813 (line in Coconut source)

        if not _coconut_match_check_9:  #816 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #816 (line in Coconut source)
            if _coconut_match_args_len == 2:  #816 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_args[0]):  #816 (line in Coconut source)
                    if not _coconut_match_kwargs:  #816 (line in Coconut source)
                        _coconut_match_check_9 = True  #816 (line in Coconut source)
            if _coconut_match_check_9:  #816 (line in Coconut source)

                raise TypeError("mappend: tuples must have the same length")  #817 (line in Coconut source)

        if not _coconut_match_check_9:  #818 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #818 (line in Coconut source)
            if _coconut_match_args_len == 2:  #818 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], (bool, int, float, complex)):  #818 (line in Coconut source)
                    if not _coconut_match_kwargs:  #818 (line in Coconut source)
                        _coconut_match_check_9 = True  #818 (line in Coconut source)
            if _coconut_match_check_9:  #818 (line in Coconut source)

                raise TypeError(  #819 (line in Coconut source)
                    "numbers have multiple Semigroup instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #820 (line in Coconut source)


        if not _coconut_match_check_9:  #823 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #823 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #823 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #823 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #823 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_83, str):  #823 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_83  #823 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_84  #823 (line in Coconut source)
                    if not _coconut_match_kwargs:  #823 (line in Coconut source)
                        _coconut_match_check_9 = True  #823 (line in Coconut source)
            if _coconut_match_check_9:  #823 (line in Coconut source)
                x = _coconut_match_set_name_x  #823 (line in Coconut source)
                y = _coconut_match_set_name_y  #823 (line in Coconut source)
                if (defines)(y, "__fromString__"):  #823 (line in Coconut source)

                    return _coconut_tail_call_of(mappend)(  #823 (line in Coconut source)
                        method(y, "__fromString__")(x), y)  #824 (line in Coconut source)
                else:  #823 (line in Coconut source)
                    _coconut_match_check_9 = False  #823 (line in Coconut source)

        if not _coconut_match_check_9:  #826 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #826 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #826 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #826 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #826 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_85, (str, bytes, list)):  #826 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_85  #826 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_86  #826 (line in Coconut source)
                    if not _coconut_match_kwargs:  #826 (line in Coconut source)
                        _coconut_match_check_9 = True  #826 (line in Coconut source)
            if _coconut_match_check_9:  #826 (line in Coconut source)
                x = _coconut_match_set_name_x  #826 (line in Coconut source)
                y = _coconut_match_set_name_y  #826 (line in Coconut source)

                return x + y  #826 (line in Coconut source)

        if not _coconut_match_check_9:  #827 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #827 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #827 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #827 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #827 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_87, (set, frozenset)):  #827 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_87  #827 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_88  #827 (line in Coconut source)
                    if not _coconut_match_kwargs:  #827 (line in Coconut source)
                        _coconut_match_check_9 = True  #827 (line in Coconut source)
            if _coconut_match_check_9:  #827 (line in Coconut source)
                x = _coconut_match_set_name_x  #827 (line in Coconut source)
                y = _coconut_match_set_name_y  #827 (line in Coconut source)

                return x | y  #827 (line in Coconut source)

        if not _coconut_match_check_9:  #828 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #828 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #828 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #828 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #828 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_89, _Mapping):  #828 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_89  #828 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_90  #828 (line in Coconut source)
                    if not _coconut_match_kwargs:  #828 (line in Coconut source)
                        _coconut_match_check_9 = True  #828 (line in Coconut source)
            if _coconut_match_check_9:  #828 (line in Coconut source)
                x = _coconut_match_set_name_x  #828 (line in Coconut source)
                y = _coconut_match_set_name_y  #828 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, (flatten)(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: y.items(), lambda: x.items()))))  #828 (line in Coconut source)

        if not _coconut_match_check_9:  #829 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #829 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("g" in _coconut_match_kwargs)):  #829 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #829 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("g")  #829 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_91):  #829 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_91  #829 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_92  #829 (line in Coconut source)
                    if not _coconut_match_kwargs:  #829 (line in Coconut source)
                        _coconut_match_check_9 = True  #829 (line in Coconut source)
            if _coconut_match_check_9:  #829 (line in Coconut source)
                f = _coconut_match_set_name_f  #829 (line in Coconut source)
                g = _coconut_match_set_name_g  #829 (line in Coconut source)

                return lambda *args, **kwargs: mappend(  #829 (line in Coconut source)
                    f(*args, **kwargs), g(*args, **kwargs))  #830 (line in Coconut source)

        if not _coconut_match_check_9:  #832 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #832 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #832 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #832 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #832 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_93, _Iterator):  #832 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_93  #832 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_94  #832 (line in Coconut source)
                    if not _coconut_match_kwargs:  #832 (line in Coconut source)
                        _coconut_match_check_9 = True  #832 (line in Coconut source)
            if _coconut_match_check_9:  #832 (line in Coconut source)
                x = _coconut_match_set_name_x  #832 (line in Coconut source)
                y = _coconut_match_set_name_y  #832 (line in Coconut source)

                return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #832 (line in Coconut source)


        if not _coconut_match_check_9:  #834 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #834 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #834 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #834 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #834 (line in Coconut source)
                if (_is_data)(_coconut_match_temp_95):  #834 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_95  #834 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_96  #834 (line in Coconut source)
                    if not _coconut_match_kwargs:  #834 (line in Coconut source)
                        _coconut_match_check_9 = True  #834 (line in Coconut source)
            if _coconut_match_check_9:  #834 (line in Coconut source)
                x = _coconut_match_set_name_x  #834 (line in Coconut source)
                y = _coconut_match_set_name_y  #834 (line in Coconut source)

                return _coconut_tail_call_of(safe_call(  #835 (line in Coconut source)
                    _coconut_implicit_lambda(lambda _=None:  #837 (line in Coconut source)
                    rebuild(x, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))))  #835 (line in Coconut source)
                    .expect_error(TypeError)  #836 (line in Coconut source)
                    .result_or_else)(lambda _: noInstance("Semigroup", x))  #837 (line in Coconut source)

        if not _coconut_match_check_9:  #839 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #839 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #839 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #839 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #839 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_97, _Iterable):  #839 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_97  #839 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_98  #839 (line in Coconut source)
                    if not _coconut_match_kwargs:  #839 (line in Coconut source)
                        _coconut_match_check_9 = True  #839 (line in Coconut source)
            if _coconut_match_check_9:  #839 (line in Coconut source)
                x = _coconut_match_set_name_x  #839 (line in Coconut source)
                y = _coconut_match_set_name_y  #839 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #839 (line in Coconut source)

        if not _coconut_match_check_9:  #840 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #840 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #840 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #840 (line in Coconut source)
                if not _coconut_match_kwargs:  #840 (line in Coconut source)
                    _coconut_match_check_9 = True  #840 (line in Coconut source)
            if _coconut_match_check_9:  #840 (line in Coconut source)
                x = _coconut_match_set_name_x  #840 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Semigroup", x)  #840 (line in Coconut source)



        if _coconut_match_check_9 is False:  #806 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mappend', _coconut_match_args, _coconut_match_kwargs)  #806 (line in Coconut source)




if TYPE_CHECKING:  #843 (line in Coconut source)
    _coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #843 (line in Coconut source)
    def mappend(x: _coconut_typevar_A_10, y: _coconut_typevar_A_10) -> _coconut_typevar_A_10:  #843 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #843 (line in Coconut source)

        if _coconut.isinstance(x, Mempty):  #853 (line in Coconut source)
            return y  #853 (line in Coconut source)
        if _coconut.isinstance(y, Mempty):  #854 (line in Coconut source)
            return x  #854 (line in Coconut source)
        return (lambda rx: _mappend(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #855 (line in Coconut source)


else:  #843 (line in Coconut source)
    @_coconut_match_params('0 x, y')  #843 (line in Coconut source)
    def mappend(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #843 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #843 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #843 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #843 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #843 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #843 (line in Coconut source)
        if not _coconut_match_check_10:  #853 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #853 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #853 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[0]  #853 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #853 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_99, Mempty):  #853 (line in Coconut source)
                    _coconut_match_temp_101 = _coconut_match_data_fields(_coconut_match_temp_99, Mempty, 'Mempty', 0)  #853 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_100  #853 (line in Coconut source)
                    if _coconut_match_temp_101 is not None:  #853 (line in Coconut source)
                        if not _coconut_match_kwargs:  #853 (line in Coconut source)
                            _coconut_match_check_10 = True  #853 (line in Coconut source)
            if _coconut_match_check_10:  #853 (line in Coconut source)
                y = _coconut_match_set_name_y  #853 (line in Coconut source)

                return y  #853 (line in Coconut source)

        if not _coconut_match_check_10:  #854 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #854 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #854 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #854 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[1]  #854 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_102, Mempty):  #854 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_data_fields(_coconut_match_temp_102, Mempty, 'Mempty', 0)  #854 (line in Coconut source)
                    if _coconut_match_temp_103 is not None:  #854 (line in Coconut source)
                        if not _coconut_match_kwargs:  #854 (line in Coconut source)
                            _coconut_match_check_10 = True  #854 (line in Coconut source)
            if _coconut_match_check_10:  #854 (line in Coconut source)
                x = _coconut_match_set_name_x  #854 (line in Coconut source)

                return x  #854 (line in Coconut source)

        if not _coconut_match_check_10:  #855 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #855 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #855 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #855 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #855 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_104  #855 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_105  #855 (line in Coconut source)
                if not _coconut_match_kwargs:  #855 (line in Coconut source)
                    _coconut_match_check_10 = True  #855 (line in Coconut source)
            if _coconut_match_check_10:  #855 (line in Coconut source)
                x = _coconut_match_set_name_x  #855 (line in Coconut source)
                y = _coconut_match_set_name_y  #855 (line in Coconut source)

                return (lambda rx: _mappend(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #855 (line in Coconut source)



        if _coconut_match_check_10 is False:  #843 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mappend[A]', _coconut_match_args, _coconut_match_kwargs)  #843 (line in Coconut source)




_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #858 (line in Coconut source)

def mconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> _coconut_typevar_A_11:  #858 (line in Coconut source)
    """
    mconcat :: Monoid a => [a] -> a
    """  #861 (line in Coconut source)
    return (reduce)(lambda acc, x: mappend(x, acc), reversed(tuple(xs)), mempty)  #862 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcat)  #858 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #865 (line in Coconut source)

def sconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_12]) -> _coconut_typevar_A_12:  #865 (line in Coconut source)
    """
    sconcat :: Semigroup a => NonEmpty a -> a
    """  #868 (line in Coconut source)
    return reduce(mappend, xs)  #869 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sconcat)  #865 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #872 (line in Coconut source)

@_coconut_tco  #877 (line in Coconut source)
def stimes(n: int, x: _coconut_typevar_A_13) -> _coconut_typevar_A_13:  #872 (line in Coconut source)
    """
    stimes :: (Integral b, Semigroup a) => b -> a -> a
    -- overridden by the __stimes__ method, for types where any n makes sense (such as groups)
    --  or that have a faster way
    """  #877 (line in Coconut source)
    if (defines)(x, "__stimes__"):  #878 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__stimes__"))(n)  #879 (line in Coconut source)
    if n <= 0:  #880 (line in Coconut source)
        raise ValueError("stimes: positive multiplier expected")  #881 (line in Coconut source)
    return _coconut_tail_call_of((sconcat))((x,) * n)  #882 (line in Coconut source)


# Alternative and MonadPlus:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stimes)  #872 (line in Coconut source)


if TYPE_CHECKING:  #888 (line in Coconut source)
    @_coconut_tco  #888 (line in Coconut source)
    def _alt(x: T.Any, y: T.Any) -> T.Any:  #888 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #888 (line in Coconut source)

        _coconut_case_x_13 = x  #891 (line in Coconut source)
        _coconut_case_y_8 = y  #891 (line in Coconut source)
        if (defines)(_coconut_case_x_13, "__alt__"):  #891 (line in Coconut source)
            return method(_coconut_case_x_13, "__alt__")(_coconut_case_y_8)  #891 (line in Coconut source)
        _coconut_case_item_34 = x  #892 (line in Coconut source)
        if _coconut.bool():  #892 (line in Coconut source)
            return y  #892 (line in Coconut source)
        # a monad transformer that has no instance of its own uses the inner monad's
        _coconut_case_x_14 = _coconut_sentinel  #894 (line in Coconut source)
        _coconut_case_y_9 = y  #894 (line in Coconut source)
        if (defines)(_coconut_case_x_14, "__controlT__"):  #894 (line in Coconut source)
            return method(_coconut_case_x_14, "__controlT__")(  #894 (line in Coconut source)
                lambda run: (alt)(run(_coconut_case_x_14), run(_coconut_case_y_9)))  #895 (line in Coconut source)
        _coconut_case_instance_37 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #897 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_37):  #897 (line in Coconut source)
            _coconut_case_x_15 = _coconut_sentinel  #897 (line in Coconut source)
            return ByType(  #897 (line in Coconut source)
                "<|>", lambda example: alt((asTypeOf)(_coconut_case_x_15, example), (asTypeOf)(y, example)))  #898 (line in Coconut source)
        _coconut_case_item_35 = x  #900 (line in Coconut source)
        if _coconut.bool():  #900 (line in Coconut source)
            _coconut_case_x_16 = _coconut_sentinel  #900 (line in Coconut source)
            return _coconut_case_x_16 + y  #900 (line in Coconut source)
        _coconut_case_instance_38 = _coconut.instance_of(_Iterator, _coconut.typing.cast(_Iterator, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #901 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_38):  #901 (line in Coconut source)
            _coconut_case_x_17 = _coconut_sentinel  #901 (line in Coconut source)
            return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_case_x_17), _coconut_eager_thunk(lambda: y))))  #901 (line in Coconut source)
        _coconut_case_instance_39 = _coconut.instance_of(_Iterable, _coconut.typing.cast(_Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #902 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_39):  #902 (line in Coconut source)
            _coconut_case_x_18 = _coconut_sentinel  #902 (line in Coconut source)
            return rebuild(_coconut_case_x_18, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_case_x_18), _coconut_eager_thunk(lambda: y)))))  #902 (line in Coconut source)
        _coconut_case_x_19 = _coconut_sentinel  #903 (line in Coconut source)
        return noInstance("Alternative", _coconut_case_x_19)  #903 (line in Coconut source)


else:  #888 (line in Coconut source)
    @_coconut_tco  #888 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #888 (line in Coconut source)
    def _alt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #888 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #888 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #888 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #888 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #888 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #888 (line in Coconut source)
        if not _coconut_match_check_11:  #891 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #891 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #891 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #891 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #891 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_106  #891 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_107  #891 (line in Coconut source)
                if not _coconut_match_kwargs:  #891 (line in Coconut source)
                    _coconut_match_check_11 = True  #891 (line in Coconut source)
            if _coconut_match_check_11:  #891 (line in Coconut source)
                x = _coconut_match_set_name_x  #891 (line in Coconut source)
                y = _coconut_match_set_name_y  #891 (line in Coconut source)
                if (defines)(x, "__alt__"):  #891 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__alt__"))(y)  #891 (line in Coconut source)
                else:  #891 (line in Coconut source)
                    _coconut_match_check_11 = False  #891 (line in Coconut source)

        if not _coconut_match_check_11:  #892 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #892 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #892 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], (Fail, Empty)):  #892 (line in Coconut source)
                    _coconut_match_temp_108 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #892 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_108  #892 (line in Coconut source)
                    if not _coconut_match_kwargs:  #892 (line in Coconut source)
                        _coconut_match_check_11 = True  #892 (line in Coconut source)
            if _coconut_match_check_11:  #892 (line in Coconut source)
                y = _coconut_match_set_name_y  #892 (line in Coconut source)

                return y  #892 (line in Coconut source)


        if not _coconut_match_check_11:  #894 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #894 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #894 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #894 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #894 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_109  #894 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_110  #894 (line in Coconut source)
                if not _coconut_match_kwargs:  #894 (line in Coconut source)
                    _coconut_match_check_11 = True  #894 (line in Coconut source)
            if _coconut_match_check_11:  #894 (line in Coconut source)
                x = _coconut_match_set_name_x  #894 (line in Coconut source)
                y = _coconut_match_set_name_y  #894 (line in Coconut source)
                if (defines)(x, "__controlT__"):  #894 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__controlT__"))(  #894 (line in Coconut source)
                        lambda run: (alt)(run(x), run(y)))  #895 (line in Coconut source)
                else:  #894 (line in Coconut source)
                    _coconut_match_check_11 = False  #894 (line in Coconut source)

        if not _coconut_match_check_11:  #897 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #897 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #897 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #897 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #897 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_111, Polymorphic):  #897 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_111  #897 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_112  #897 (line in Coconut source)
                    if not _coconut_match_kwargs:  #897 (line in Coconut source)
                        _coconut_match_check_11 = True  #897 (line in Coconut source)
            if _coconut_match_check_11:  #897 (line in Coconut source)
                x = _coconut_match_set_name_x  #897 (line in Coconut source)
                y = _coconut_match_set_name_y  #897 (line in Coconut source)

                return ByType(  #897 (line in Coconut source)
                    "<|>", lambda example: alt((asTypeOf)(x, example), (asTypeOf)(y, example)))  #898 (line in Coconut source)

        if not _coconut_match_check_11:  #900 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #900 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #900 (line in Coconut source)
                _coconut_match_temp_113 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #900 (line in Coconut source)
                _coconut_match_temp_114 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #900 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_113, (str, bytes, list, tuple)):  #900 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_113  #900 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_114  #900 (line in Coconut source)
                    if not _coconut_match_kwargs:  #900 (line in Coconut source)
                        _coconut_match_check_11 = True  #900 (line in Coconut source)
            if _coconut_match_check_11:  #900 (line in Coconut source)
                x = _coconut_match_set_name_x  #900 (line in Coconut source)
                y = _coconut_match_set_name_y  #900 (line in Coconut source)

                return x + y  #900 (line in Coconut source)

        if not _coconut_match_check_11:  #901 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #901 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #901 (line in Coconut source)
                _coconut_match_temp_115 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #901 (line in Coconut source)
                _coconut_match_temp_116 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #901 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_115, _Iterator):  #901 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_115  #901 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_116  #901 (line in Coconut source)
                    if not _coconut_match_kwargs:  #901 (line in Coconut source)
                        _coconut_match_check_11 = True  #901 (line in Coconut source)
            if _coconut_match_check_11:  #901 (line in Coconut source)
                x = _coconut_match_set_name_x  #901 (line in Coconut source)
                y = _coconut_match_set_name_y  #901 (line in Coconut source)

                return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #901 (line in Coconut source)

        if not _coconut_match_check_11:  #902 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #902 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #902 (line in Coconut source)
                _coconut_match_temp_117 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #902 (line in Coconut source)
                _coconut_match_temp_118 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #902 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_117, _Iterable):  #902 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_117  #902 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_118  #902 (line in Coconut source)
                    if not _coconut_match_kwargs:  #902 (line in Coconut source)
                        _coconut_match_check_11 = True  #902 (line in Coconut source)
            if _coconut_match_check_11:  #902 (line in Coconut source)
                x = _coconut_match_set_name_x  #902 (line in Coconut source)
                y = _coconut_match_set_name_y  #902 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(x, _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #902 (line in Coconut source)

        if not _coconut_match_check_11:  #903 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #903 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #903 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #903 (line in Coconut source)
                if not _coconut_match_kwargs:  #903 (line in Coconut source)
                    _coconut_match_check_11 = True  #903 (line in Coconut source)
            if _coconut_match_check_11:  #903 (line in Coconut source)
                x = _coconut_match_set_name_x  #903 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Alternative", x)  #903 (line in Coconut source)



        if _coconut_match_check_11 is False:  #888 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _alt', _coconut_match_args, _coconut_match_kwargs)  #888 (line in Coconut source)




if TYPE_CHECKING:  #906 (line in Coconut source)
    @_coconut_tco  #906 (line in Coconut source)
    def alt(x: T.Any, y: T.Any) -> T.Any:  #906 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #906 (line in Coconut source)

        if _coconut.isinstance(x, Empty):  #914 (line in Coconut source)
            return y  #914 (line in Coconut source)
        if _coconut.isinstance(y, Empty):  #915 (line in Coconut source)
            return x  #915 (line in Coconut source)
        _coconut_case_item_36 = x  #916 (line in Coconut source)
        _coconut_case_instance_40 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #916 (line in Coconut source)
        if _coconut.bool():  #919 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_36, _coconut_case_instance_40)  #919 (line in Coconut source)
            _coconut_case_x_20 = _coconut_case_item_36  #919 (line in Coconut source)
            _coconut_case_y_10 = y  #919 (line in Coconut source)
            if (defines)(_coconut_case_x_20, "__alt__"):  #919 (line in Coconut source)
                return method(_coconut_case_x_20, "__alt__")(_coconut_case_y_10)  #920 (line in Coconut source)
        _coconut_case_instance_41 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #921 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_41):  #921 (line in Coconut source)
            _coconut_case_x_21 = _coconut_sentinel  #921 (line in Coconut source)
            return (alt)(_coconut_case_x_21.generalize(), y)  #921 (line in Coconut source)
        _coconut_case_item_37 = x  #922 (line in Coconut source)
        _coconut_case_instance_42 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #922 (line in Coconut source)
        _coconut_case_item_38 = y  #922 (line in Coconut source)
        _coconut_case_instance_43 = _coconut.instance_of(Generalizable, _coconut.typing.cast(Generalizable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #922 (line in Coconut source)
        if _coconut.bool():  #925 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_37, _coconut_case_instance_42)  #925 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_38, _coconut_case_instance_43)  #925 (line in Coconut source)
            _coconut_case_x_22 = _coconut_case_item_37  #925 (line in Coconut source)
            _coconut_case_y_11 = _coconut_case_item_38  #925 (line in Coconut source)
            if not ((defines)(_coconut_case_y_11, "__alt__") and (_coconut.isinstance)(_coconut_case_x_22, (Pure, Fail))):  #925 (line in Coconut source)
                return (alt)(_coconut_case_x_22, _coconut_case_y_11.generalize())  #926 (line in Coconut source)
        _coconut_case_x_23 = _coconut_case_y_12 = _coconut_sentinel  #927 (line in Coconut source)
        return (lambda rx: _alt(rx, (asTypeOf)(_coconut_case_y_12, rx)))(((asTypeOf)(_coconut_case_x_23, _coconut_case_y_12)))  #927 (line in Coconut source)


else:  #906 (line in Coconut source)
    @_coconut_tco  #906 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #906 (line in Coconut source)
    def alt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #906 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #906 (line in Coconut source)
        while True:  #906 (line in Coconut source)

            _coconut_match_check_12 = False  # type: _coconut.bool  #906 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #906 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #906 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #906 (line in Coconut source)
            if not _coconut_match_check_12:  #914 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #914 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #914 (line in Coconut source)
                    _coconut_match_temp_119 = _coconut_match_args[0]  #914 (line in Coconut source)
                    _coconut_match_temp_120 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #914 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_119, Empty):  #914 (line in Coconut source)
                        _coconut_match_temp_121 = _coconut_match_data_fields(_coconut_match_temp_119, Empty, 'Empty', 0)  #914 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_120  #914 (line in Coconut source)
                        if _coconut_match_temp_121 is not None:  #914 (line in Coconut source)
                            if not _coconut_match_kwargs:  #914 (line in Coconut source)
                                _coconut_match_check_12 = True  #914 (line in Coconut source)
                if _coconut_match_check_12:  #914 (line in Coconut source)
                    y = _coconut_match_set_name_y  #914 (line in Coconut source)

                    return y  #914 (line in Coconut source)

            if not _coconut_match_check_12:  #915 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #915 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #915 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #915 (line in Coconut source)
                    _coconut_match_temp_122 = _coconut_match_args[1]  #915 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_122, Empty):  #915 (line in Coconut source)
                        _coconut_match_temp_123 = _coconut_match_data_fields(_coconut_match_temp_122, Empty, 'Empty', 0)  #915 (line in Coconut source)
                        if _coconut_match_temp_123 is not None:  #915 (line in Coconut source)
                            if not _coconut_match_kwargs:  #915 (line in Coconut source)
                                _coconut_match_check_12 = True  #915 (line in Coconut source)
                if _coconut_match_check_12:  #915 (line in Coconut source)
                    x = _coconut_match_set_name_x  #915 (line in Coconut source)

                    return x  #915 (line in Coconut source)

            if not _coconut_match_check_12:  #916 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #916 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #916 (line in Coconut source)
                    _coconut_match_temp_124 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #916 (line in Coconut source)
                    _coconut_match_temp_125 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #916 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_124, Generalizable):  #916 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_124  #916 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_125  #916 (line in Coconut source)
                        if not _coconut_match_kwargs:  #916 (line in Coconut source)
                            _coconut_match_check_12 = True  #916 (line in Coconut source)
                if _coconut_match_check_12:  #916 (line in Coconut source)
                    x = _coconut_match_set_name_x  #916 (line in Coconut source)
                    y = _coconut_match_set_name_y  #916 (line in Coconut source)
                    if (defines)(x, "__alt__"):  #919 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__alt__"))(y)  #920 (line in Coconut source)
                    else:  #919 (line in Coconut source)
                        _coconut_match_check_12 = False  #916 (line in Coconut source)

            if not _coconut_match_check_12:  #921 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #921 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #921 (line in Coconut source)
                    _coconut_match_temp_126 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #921 (line in Coconut source)
                    _coconut_match_temp_127 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #921 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_126, Generalizable):  #921 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_126  #921 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_127  #921 (line in Coconut source)
                        if not _coconut_match_kwargs:  #921 (line in Coconut source)
                            _coconut_match_check_12 = True  #921 (line in Coconut source)
                if _coconut_match_check_12:  #921 (line in Coconut source)
                    x = _coconut_match_set_name_x  #921 (line in Coconut source)
                    y = _coconut_match_set_name_y  #921 (line in Coconut source)

                    try:  #921 (line in Coconut source)
                        _coconut_tre_check_0 = alt is _coconut_recursive_func_1  #921 (line in Coconut source)
                    except _coconut.NameError:  #921 (line in Coconut source)
                        _coconut_tre_check_0 = False  #921 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #921 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (x.generalize(), y,), {}  #921 (line in Coconut source)
                        continue  #921 (line in Coconut source)
                    else:  #921 (line in Coconut source)
                        return _coconut_tail_call_of(alt)(x.generalize(), y)  #921 (line in Coconut source)


            if not _coconut_match_check_12:  #922 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #922 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #922 (line in Coconut source)
                    _coconut_match_temp_128 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #922 (line in Coconut source)
                    _coconut_match_temp_129 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #922 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_128, Polymorphic):  #922 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_128  #922 (line in Coconut source)
                        if (_coconut.isinstance)(_coconut_match_temp_129, Generalizable):  #922 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_129  #922 (line in Coconut source)
                            if not _coconut_match_kwargs:  #922 (line in Coconut source)
                                _coconut_match_check_12 = True  #922 (line in Coconut source)
                if _coconut_match_check_12:  #922 (line in Coconut source)
                    x = _coconut_match_set_name_x  #922 (line in Coconut source)
                    y = _coconut_match_set_name_y  #922 (line in Coconut source)
                    if not ((defines)(y, "__alt__") and (_coconut.isinstance)(x, (Pure, Fail))):  #925 (line in Coconut source)

                        try:  #926 (line in Coconut source)
                            _coconut_tre_check_0 = alt is _coconut_recursive_func_1  #926 (line in Coconut source)
                        except _coconut.NameError:  #926 (line in Coconut source)
                            _coconut_tre_check_0 = False  #926 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #926 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (x,  #922 (line in Coconut source)
                                y.generalize(),), {}  #926 (line in Coconut source)
                            continue  #922 (line in Coconut source)
                        else:  #926 (line in Coconut source)
                            return _coconut_tail_call_of(alt)(x, y.generalize())  #926 (line in Coconut source)

                    else:  #925 (line in Coconut source)
                        _coconut_match_check_12 = False  #922 (line in Coconut source)

            if not _coconut_match_check_12:  #927 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #927 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #927 (line in Coconut source)
                    _coconut_match_temp_130 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #927 (line in Coconut source)
                    _coconut_match_temp_131 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #927 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_130  #927 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_131  #927 (line in Coconut source)
                    if not _coconut_match_kwargs:  #927 (line in Coconut source)
                        _coconut_match_check_12 = True  #927 (line in Coconut source)
                if _coconut_match_check_12:  #927 (line in Coconut source)
                    x = _coconut_match_set_name_x  #927 (line in Coconut source)
                    y = _coconut_match_set_name_y  #927 (line in Coconut source)

                    return (lambda rx: _alt(rx, (asTypeOf)(y, rx)))(((asTypeOf)(x, y)))  #927 (line in Coconut source)



            if _coconut_match_check_12 is False:  #906 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def alt', _coconut_match_args, _coconut_match_kwargs)  #906 (line in Coconut source)
            return None  #906 (line in Coconut source)

    _coconut_recursive_func_1 = alt  #906 (line in Coconut source)



mplus = alt  #930 (line in Coconut source)

#: mzero :: MonadPlus m => m a
mzero: T.Any = empty  #933 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #933 (line in Coconut source)


@_coconut_tco  #936 (line in Coconut source)
def guard(cond: bool) -> T.Any:  #936 (line in Coconut source)
    """
    guard :: Alternative f => Bool -> f ()
    """  #939 (line in Coconut source)
    if cond:  #940 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #940 (line in Coconut source)
    return empty  #940 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(guard)  #936 (line in Coconut source)


@_coconut_tco  #943 (line in Coconut source)
def optional(xs: T.Any) -> T.Any:  #943 (line in Coconut source)
    """
    import Control.Applicative
    optional :: Alternative f => f a -> f (Maybe a)
    """  #947 (line in Coconut source)
    from prelude.base.types import Just  #948 (line in Coconut source)
    from prelude.base.types import nothing  #948 (line in Coconut source)
    return _coconut_tail_call_of((alt))(fmap(Just, xs), pure(nothing))  #949 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #943 (line in Coconut source)


if TYPE_CHECKING:  #952 (line in Coconut source)
    @_coconut_tco  #952 (line in Coconut source)
    def onwards(m: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #952 (line in Coconut source)
        """bind, without going a level deeper if there's no action to run."""  #952 (line in Coconut source)

        if _coconut.isinstance(m, Pure):  #955 (line in Coconut source)
            x = m.val  #955 (line in Coconut source)
            return func(x)  #955 (line in Coconut source)
        return (bind)(m, func)  #956 (line in Coconut source)


else:  #952 (line in Coconut source)
    @_coconut_tco  #952 (line in Coconut source)
    @_coconut_match_params('0 m, func', {"m": 'T.Any', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "return": 'T.Any'})  #952 (line in Coconut source)
    def onwards(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #952 (line in Coconut source)
        """bind, without going a level deeper if there's no action to run."""  #952 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #952 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #952 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #952 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #952 (line in Coconut source)
        if not _coconut_match_check_13:  #955 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #955 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #955 (line in Coconut source)
                _coconut_match_temp_132 = _coconut_match_args[0]  #955 (line in Coconut source)
                _coconut_match_temp_133 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #955 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_132, Pure):  #955 (line in Coconut source)
                    _coconut_match_temp_134 = _coconut_match_data_fields(_coconut_match_temp_132, Pure, 'Pure', 1)  #955 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_133  #955 (line in Coconut source)
                    if _coconut_match_temp_134 is not None:  #955 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_134[0]  #955 (line in Coconut source)
                        if not _coconut_match_kwargs:  #955 (line in Coconut source)
                            _coconut_match_check_13 = True  #955 (line in Coconut source)
            if _coconut_match_check_13:  #955 (line in Coconut source)
                x = _coconut_match_set_name_x  #955 (line in Coconut source)
                func = _coconut_match_set_name_func  #955 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #955 (line in Coconut source)

        if not _coconut_match_check_13:  #956 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #956 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #956 (line in Coconut source)
                _coconut_match_temp_135 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #956 (line in Coconut source)
                _coconut_match_temp_136 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #956 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_135  #956 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_136  #956 (line in Coconut source)
                if not _coconut_match_kwargs:  #956 (line in Coconut source)
                    _coconut_match_check_13 = True  #956 (line in Coconut source)
            if _coconut_match_check_13:  #956 (line in Coconut source)
                m = _coconut_match_set_name_m  #956 (line in Coconut source)
                func = _coconut_match_set_name_func  #956 (line in Coconut source)

                return _coconut_tail_call_of((bind))(m, func)  #956 (line in Coconut source)



        if _coconut_match_check_13 is False:  #952 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def onwards', _coconut_match_args, _coconut_match_kwargs)  #952 (line in Coconut source)




__all__ = [  #959 (line in Coconut source)
    "onwards",  #960 (line in Coconut source)
    "bot",  #961 (line in Coconut source)
    "Monadic",  #962 (line in Coconut source)
    "Polymorphic",  #963 (line in Coconut source)
    "Pure",  #964 (line in Coconut source)
    "Fail",  #965 (line in Coconut source)
    "Mempty",  #966 (line in Coconut source)
    "Empty",  #967 (line in Coconut source)
    "Deferred",  #968 (line in Coconut source)
    "DeferredBind",  #969 (line in Coconut source)
    "Lift",  #970 (line in Coconut source)
    "LiftIO",  #971 (line in Coconut source)
    "lift",  #972 (line in Coconut source)
    "liftIO",  #973 (line in Coconut source)
    "rebuild",  #974 (line in Coconut source)
    "pure_as",  #975 (line in Coconut source)
    "fail_as",  #976 (line in Coconut source)
    "mempty_as",  #977 (line in Coconut source)
    "empty_as",  #978 (line in Coconut source)
    "mempty",  #979 (line in Coconut source)
    "empty",  #980 (line in Coconut source)
    "pure",  #981 (line in Coconut source)
    "return_",  #982 (line in Coconut source)
    "fail",  #983 (line in Coconut source)
    "asTypeOf",  #984 (line in Coconut source)
    "asActionOf",  #985 (line in Coconut source)
    "SupportsFmap",  #986 (line in Coconut source)
    "fmap",  #987 (line in Coconut source)
    "fmapConst",  #988 (line in Coconut source)
    "fmapFlipped",  #989 (line in Coconut source)
    "fmapConstFlipped",  #990 (line in Coconut source)
    "void",  #991 (line in Coconut source)
    "ap",  #992 (line in Coconut source)
    "liftA",  #993 (line in Coconut source)
    "liftA2",  #994 (line in Coconut source)
    "liftA3",  #995 (line in Coconut source)
    "seqAr",  #996 (line in Coconut source)
    "seqAl",  #997 (line in Coconut source)
    "apFlipped",  #998 (line in Coconut source)
    "SupportsBind",  #999 (line in Coconut source)
    "bind",  #1000 (line in Coconut source)
    "bindFrom",  #1001 (line in Coconut source)
    "seqM",  #1002 (line in Coconut source)
    "join",  #1003 (line in Coconut source)
    "kleisli",  #1004 (line in Coconut source)
    "kleisliFrom",  #1005 (line in Coconut source)
    "liftM",  #1006 (line in Coconut source)
    "liftM2",  #1007 (line in Coconut source)
    "mappend",  #1008 (line in Coconut source)
    "mconcat",  #1009 (line in Coconut source)
    "sconcat",  #1010 (line in Coconut source)
    "stimes",  #1011 (line in Coconut source)
    "alt",  #1012 (line in Coconut source)
    "mplus",  #1013 (line in Coconut source)
    "mzero",  #1014 (line in Coconut source)
    "guard",  #1015 (line in Coconut source)
    "optional"]  #1016 (line in Coconut source)
