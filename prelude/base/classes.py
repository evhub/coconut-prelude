#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe02bc369

# Compiled with Coconut version 3.3.1-post_dev10
# This file was compiled from ../../prelude-source/base/classes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The core type class machinery of coconut-prelude.

Haskell's type classes are implemented as functions that dispatch on magic
methods, falling back on sensible default instances for Python's built-in
types. To make a type an instance of a class, define the corresponding magic
methods on it:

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
_coconut_header_info = ('3.3.1-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #31 (line in Coconut source)
    import typing as T  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    try:  #31 (line in Coconut source)
        T = _coconut.typing  #31 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #31 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #31 (line in Coconut source)
from collections.abc import Iterable as _Iterable  #32 (line in Coconut source)
from collections.abc import Iterator as _Iterator  #32 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #32 (line in Coconut source)


# Coconut's built-in fmap, before we shadow it
_builtin_fmap: T.Any = fmap  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)


# Bottom:
bot: T.Any = T.cast(T.Any, ...)  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)


# Placeholders for return-type polymorphism:


class Polymorphic():  #50 (line in Coconut source)
    """
    Base class of the placeholder values pure(x), fail(msg), mempty, and
    empty, whose concrete type is decided by the values they are combined with.
    """  #54 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)

    def resolve_as(self, example: T.Any) -> T.Any:  #57 (line in Coconut source)
        """Convert this placeholder into a value of the same type as example."""  #58 (line in Coconut source)
        raise NotImplementedError  #59 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #59 (line in Coconut source)

def _type_of(example: T.Any) -> type:  #62 (line in Coconut source)
    return example if (isinstance)(example, type) else type(example)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_of)  #62 (line in Coconut source)


def _is_plain_tuple(example: T.Any) -> bool:  #66 (line in Coconut source)
    return _type_of(example) is tuple  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_plain_tuple)  #66 (line in Coconut source)


def _is_function(obj: T.Any) -> bool:  #70 (line in Coconut source)
    """Whether obj should get the function (reader) instances."""  #71 (line in Coconut source)
    return callable(obj) and not (isinstance)(obj, (_Iterable, Polymorphic))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_function)  #70 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def _rebuild_string(cls: type, items: T.Tuple[T.Any, ...]) -> T.Any:  #75 (line in Coconut source)
    """Rebuild a string type, falling back to a list if the items don't fit (as for [Char] in Haskell)."""  #76 (line in Coconut source)
    if issubclass(cls, str):  #77 (line in Coconut source)
        if all(((isinstance)(x, str) and len(x) == 1 for x in items)):  #78 (line in Coconut source)
            return _coconut_tail_call("".join, items)  #78 (line in Coconut source)
        return list(items)  #78 (line in Coconut source)
    if all(((isinstance)(x, int) and 0 <= x < 256 for x in items)):  #79 (line in Coconut source)
        if issubclass(cls, bytearray):  #80 (line in Coconut source)
            return _coconut_tail_call(bytearray, items)  #80 (line in Coconut source)
        return bytes(items)  #80 (line in Coconut source)
    return list(items)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rebuild_string)  #75 (line in Coconut source)


def _is_subtype(example: T.Any, classes: _coconut.typing.Union[type, T.Tuple[type, ...]]) -> bool:  #84 (line in Coconut source)
    return (issubclass)(_type_of(example), classes)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subtype)  #84 (line in Coconut source)


if TYPE_CHECKING:  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    def rebuild(example: T.Any, items: _coconut.typing.Iterable[T.Any]) -> T.Any:  #88 (line in Coconut source)
        """Build a container like example (an instance or a type) holding items."""  #88 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    @_coconut_mark_as_match  #89 (line in Coconut source)
    def rebuild(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)
        """Build a container like example (an instance or a type) holding items."""  #88 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #88 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #88 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #88 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #88 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #88 (line in Coconut source)
        if not _coconut_match_check_0:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #91 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #91 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #91 (line in Coconut source)
            if TYPE_CHECKING:  #91 (line in Coconut source)
                example = _coconut_sentinel  #91 (line in Coconut source)
                items = _coconut_sentinel  #91 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("items" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("example")  #91 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("items")  #91 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_0  #91 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_1  #91 (line in Coconut source)
                if not _coconut_match_kwargs:  #91 (line in Coconut source)
                    _coconut_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #91 (line in Coconut source)
                    example = _coconut_match_set_name_example  #91 (line in Coconut source)
                if _coconut_match_set_name_items is not _coconut_sentinel:  #91 (line in Coconut source)
                    items = _coconut_match_set_name_items  #91 (line in Coconut source)
            if _coconut_match_check_0 and not (_is_subtype(example, (str, bytes, bytearray))):  #91 (line in Coconut source)
                _coconut_match_check_0 = False  #91 (line in Coconut source)

            if _coconut_match_check_0:  #91 (line in Coconut source)

                    if TYPE_CHECKING:  #91 (line in Coconut source)
                        assert _is_subtype(example, (str, bytes, bytearray))  #91 (line in Coconut source)
                    return _coconut_tail_call(_rebuild_string, _type_of(example), tuple(items))  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #94 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #94 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #94 (line in Coconut source)
            if TYPE_CHECKING:  #94 (line in Coconut source)
                example = _coconut_sentinel  #94 (line in Coconut source)
                items = _coconut_sentinel  #94 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("items" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("example")  #94 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("items")  #94 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_2  #94 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_3  #94 (line in Coconut source)
                if not _coconut_match_kwargs:  #94 (line in Coconut source)
                    _coconut_match_check_0 = True  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #94 (line in Coconut source)
                    example = _coconut_match_set_name_example  #94 (line in Coconut source)
                if _coconut_match_set_name_items is not _coconut_sentinel:  #94 (line in Coconut source)
                    items = _coconut_match_set_name_items  #94 (line in Coconut source)
            if _coconut_match_check_0 and not (_is_subtype(example, range)):  #94 (line in Coconut source)
                _coconut_match_check_0 = False  #94 (line in Coconut source)

            if _coconut_match_check_0:  #94 (line in Coconut source)

                    if TYPE_CHECKING:  #94 (line in Coconut source)
                        assert _is_subtype(example, range)  #94 (line in Coconut source)
                    return list(items)  #94 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  # type: ignore  #95 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  # type: ignore  #95 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  # type: ignore  #95 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #95 (line in Coconut source)
                example = _coconut_sentinel  # type: ignore  #95 (line in Coconut source)
                items = _coconut_sentinel  # type: ignore  #95 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("items" in _coconut_match_kwargs)):  # type: ignore  #95 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("example")  # type: ignore  #95 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("items")  # type: ignore  #95 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_4  # type: ignore  #95 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_5  # type: ignore  #95 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #95 (line in Coconut source)
                    _coconut_match_check_0 = True  # type: ignore  #95 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #95 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  # type: ignore  #95 (line in Coconut source)
                    example = _coconut_match_set_name_example  # type: ignore  #95 (line in Coconut source)
                if _coconut_match_set_name_items is not _coconut_sentinel:  # type: ignore  #95 (line in Coconut source)
                    items = _coconut_match_set_name_items  # type: ignore  #95 (line in Coconut source)
            if _coconut_match_check_0 and not (_is_subtype(example, _Mapping)):  # type: ignore  #95 (line in Coconut source)
                _coconut_match_check_0 = False  # type: ignore  #95 (line in Coconut source)

            if _coconut_match_check_0:  # type: ignore  #95 (line in Coconut source)

                    if TYPE_CHECKING:  # type: ignore  #95 (line in Coconut source)
                        assert _is_subtype(example, _Mapping)  # type: ignore  #95 (line in Coconut source)
                    return _coconut_tail_call(_type_of(example), items)  # type: ignore  #95 (line in Coconut source)

        if not _coconut_match_check_0:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #96 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #96 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #96 (line in Coconut source)
            if TYPE_CHECKING:  #96 (line in Coconut source)
                example = _coconut_sentinel  #96 (line in Coconut source)
                items = _coconut_sentinel  #96 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("items" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("example")  #96 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("items")  #96 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_6  #96 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_7  #96 (line in Coconut source)
                if not _coconut_match_kwargs:  #96 (line in Coconut source)
                    _coconut_match_check_0 = True  #96 (line in Coconut source)
            if _coconut_match_check_0:  #96 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #96 (line in Coconut source)
                    example = _coconut_match_set_name_example  #96 (line in Coconut source)
                if _coconut_match_set_name_items is not _coconut_sentinel:  #96 (line in Coconut source)
                    items = _coconut_match_set_name_items  #96 (line in Coconut source)
            if _coconut_match_check_0 and not (_is_subtype(example, _Iterator) or not _is_subtype(example, _Iterable)):  #96 (line in Coconut source)
                _coconut_match_check_0 = False  #96 (line in Coconut source)

            if _coconut_match_check_0:  #96 (line in Coconut source)

                    if TYPE_CHECKING:  #96 (line in Coconut source)
                        assert _is_subtype(example, _Iterator) or not _is_subtype(example, _Iterable)  #96 (line in Coconut source)
                    return iter(tuple(items))  #96 (line in Coconut source)

        if not _coconut_match_check_0:  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #97 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #97 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #97 (line in Coconut source)
            if TYPE_CHECKING:  #97 (line in Coconut source)
                example = _coconut_sentinel  #97 (line in Coconut source)
                items = _coconut_sentinel  #97 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("example" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("items" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("example")  #97 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("items")  #97 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_8  #97 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_9  #97 (line in Coconut source)
                if not _coconut_match_kwargs:  #97 (line in Coconut source)
                    _coconut_match_check_0 = True  #97 (line in Coconut source)
            if _coconut_match_check_0:  #97 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #97 (line in Coconut source)
                    example = _coconut_match_set_name_example  #97 (line in Coconut source)
                if _coconut_match_set_name_items is not _coconut_sentinel:  #97 (line in Coconut source)
                    items = _coconut_match_set_name_items  #97 (line in Coconut source)

            if _coconut_match_check_0:  #97 (line in Coconut source)

                    return makedata(_type_of(example), *items, fallback_to_init=True)  #97 (line in Coconut source)



        if _coconut_match_check_0 is False:  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def rebuild:', _coconut_match_args)  #88 (line in Coconut source)




def _no_instance(cls_name: str, example: T.Any) -> T.NoReturn:  #100 (line in Coconut source)
    raise TypeError("no " + cls_name + " instance for " + repr(_type_of(example)))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_instance)  #100 (line in Coconut source)


def is_expected(x: T.Any) -> bool:  #104 (line in Coconut source)
    """
    Whether x is a Coconut Expected. Each separately compiled Coconut package
    has its own Expected class, so this recognizes any of them by interface.
    """  #108 (line in Coconut source)
    return (isinstance)(x, Expected) or (type(x).__name__ == "Expected" and (hasattr)(x, "and_then") and (hasattr)(x, "result_or_else"))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_expected)  #104 (line in Coconut source)


def _function_value(example: T.Any) -> bool:  #116 (line in Coconut source)
    """Whether example is a function (rather than a type), for the function instances."""  #117 (line in Coconut source)
    return _is_function(example) and not (isinstance)(example, type)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_function_value)  #116 (line in Coconut source)


def _iterable_like(example: T.Any) -> bool:  #121 (line in Coconut source)
    """Whether example is an iterable or an iterable type, for the list instances."""  #122 (line in Coconut source)
    return (isinstance)(example, _Iterable) or _is_subtype(example, _Iterable)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_iterable_like)  #121 (line in Coconut source)


if TYPE_CHECKING:  #126 (line in Coconut source)
    @_coconut_tco  #126 (line in Coconut source)
    def pure_as(x: T.Any, example: T.Any) -> T.Any:  #126 (line in Coconut source)
        """Implementation of pure(x) at the type of example."""  #126 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #126 (line in Coconut source)
else:  #126 (line in Coconut source)
    @_coconut_tco  #126 (line in Coconut source)
    @_coconut_mark_as_match  #127 (line in Coconut source)
    def pure_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)
        """Implementation of pure(x) at the type of example."""  #126 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #126 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #126 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #126 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #126 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #126 (line in Coconut source)
        if not _coconut_match_check_1:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #129 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #129 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #129 (line in Coconut source)
            if TYPE_CHECKING:  #129 (line in Coconut source)
                x = _coconut_sentinel  #129 (line in Coconut source)
                example = _coconut_sentinel  #129 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("example" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #129 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("example")  #129 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #129 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_11  #129 (line in Coconut source)
                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                    _coconut_match_check_1 = True  #129 (line in Coconut source)
            if _coconut_match_check_1:  #129 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #129 (line in Coconut source)
                    x = _coconut_match_set_name_x  #129 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #129 (line in Coconut source)
                    example = _coconut_match_set_name_example  #129 (line in Coconut source)
            if _coconut_match_check_1 and not ((hasattr)(example, "__pure__")):  #129 (line in Coconut source)
                _coconut_match_check_1 = False  #129 (line in Coconut source)

            if _coconut_match_check_1:  #129 (line in Coconut source)

                    if TYPE_CHECKING:  #129 (line in Coconut source)
                        assert (hasattr)(example, "__pure__")  #129 (line in Coconut source)
                    return _coconut_tail_call(example.__pure__, x)  #129 (line in Coconut source)

        if not _coconut_match_check_1:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #130 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #130 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                x = _coconut_sentinel  #130 (line in Coconut source)
                example = _coconut_sentinel  #130 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("example" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #130 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("example")  #130 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_13):  #130 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #130 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_13  #130 (line in Coconut source)
                    if not _coconut_match_kwargs:  #130 (line in Coconut source)
                        _coconut_match_check_1 = True  #130 (line in Coconut source)
            if _coconut_match_check_1:  #130 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #130 (line in Coconut source)
                    x = _coconut_match_set_name_x  #130 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #130 (line in Coconut source)
                    example = _coconut_match_set_name_example  #130 (line in Coconut source)

            if _coconut_match_check_1:  #130 (line in Coconut source)

                    return _coconut_tail_call(type(example), x)  #130 (line in Coconut source)

        if not _coconut_match_check_1:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #131 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #131 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                x = _coconut_sentinel  #131 (line in Coconut source)
                example = _coconut_sentinel  #131 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("example" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #131 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("example")  #131 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #131 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_15  #131 (line in Coconut source)
                if not _coconut_match_kwargs:  #131 (line in Coconut source)
                    _coconut_match_check_1 = True  #131 (line in Coconut source)
            if _coconut_match_check_1:  #131 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #131 (line in Coconut source)
                    x = _coconut_match_set_name_x  #131 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #131 (line in Coconut source)
                    example = _coconut_match_set_name_example  #131 (line in Coconut source)
            if _coconut_match_check_1 and not (example is Expected):  #131 (line in Coconut source)
                _coconut_match_check_1 = False  #131 (line in Coconut source)

            if _coconut_match_check_1:  #131 (line in Coconut source)

                    if TYPE_CHECKING:  #131 (line in Coconut source)
                        assert example is Expected  #131 (line in Coconut source)
                    return _coconut_tail_call(Expected, x)  #131 (line in Coconut source)

        if not _coconut_match_check_1:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #132 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #132 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                x = _coconut_sentinel  #132 (line in Coconut source)
                example = _coconut_sentinel  #132 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("example" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #132 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("example")  #132 (line in Coconut source)
                if (_function_value)(_coconut_match_temp_17):  #132 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_16  #132 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_17  #132 (line in Coconut source)
                    if not _coconut_match_kwargs:  #132 (line in Coconut source)
                        _coconut_match_check_1 = True  #132 (line in Coconut source)
            if _coconut_match_check_1:  #132 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #132 (line in Coconut source)
                    x = _coconut_match_set_name_x  #132 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #132 (line in Coconut source)
                    example = _coconut_match_set_name_example  #132 (line in Coconut source)

            if _coconut_match_check_1:  #132 (line in Coconut source)

                    return const(x)  #132 (line in Coconut source)

        if not _coconut_match_check_1:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #133 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #133 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #133 (line in Coconut source)
            if TYPE_CHECKING:  #133 (line in Coconut source)
                x = _coconut_sentinel  #133 (line in Coconut source)
                example = _coconut_sentinel  #133 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("example" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #133 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("example")  #133 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_19):  #133 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #133 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_19  #133 (line in Coconut source)
                    if not _coconut_match_kwargs:  #133 (line in Coconut source)
                        _coconut_match_check_1 = True  #133 (line in Coconut source)
            if _coconut_match_check_1:  #133 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #133 (line in Coconut source)
                    x = _coconut_match_set_name_x  #133 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #133 (line in Coconut source)
                    example = _coconut_match_set_name_example  #133 (line in Coconut source)

            if _coconut_match_check_1:  #133 (line in Coconut source)

                    return _coconut_tail_call(rebuild, example, (x,))  #133 (line in Coconut source)

        if not _coconut_match_check_1:  #134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #134 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #134 (line in Coconut source)
            if TYPE_CHECKING:  #134 (line in Coconut source)
                example = _coconut_sentinel  #134 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 1) != ("example" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("example")  #134 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_20  #134 (line in Coconut source)
                if not _coconut_match_kwargs:  #134 (line in Coconut source)
                    _coconut_match_check_1 = True  #134 (line in Coconut source)
            if _coconut_match_check_1:  #134 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #134 (line in Coconut source)
                    example = _coconut_match_set_name_example  #134 (line in Coconut source)

            if _coconut_match_check_1:  #134 (line in Coconut source)

                    return _coconut_tail_call(_no_instance, "Applicative", example)  #134 (line in Coconut source)



        if _coconut_match_check_1 is False:  #126 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pure_as:', _coconut_match_args)  #126 (line in Coconut source)




if TYPE_CHECKING:  #137 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    def fail_as(msg: str, example: T.Any) -> T.Any:  #137 (line in Coconut source)
        """Implementation of fail(msg) at the type of example."""  #137 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #137 (line in Coconut source)
else:  #137 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    @_coconut_mark_as_match  #138 (line in Coconut source)
    def fail_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #137 (line in Coconut source)
        """Implementation of fail(msg) at the type of example."""  #137 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #137 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #137 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #137 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #137 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #137 (line in Coconut source)
        if not _coconut_match_check_2:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #140 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_sentinel  #140 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                msg = _coconut_sentinel  #140 (line in Coconut source)
                example = _coconut_sentinel  #140 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("example" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("msg")  #140 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("example")  #140 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_21  #140 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_22  #140 (line in Coconut source)
                if not _coconut_match_kwargs:  #140 (line in Coconut source)
                    _coconut_match_check_2 = True  #140 (line in Coconut source)
            if _coconut_match_check_2:  #140 (line in Coconut source)
                if _coconut_match_set_name_msg is not _coconut_sentinel:  #140 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #140 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #140 (line in Coconut source)
                    example = _coconut_match_set_name_example  #140 (line in Coconut source)
            if _coconut_match_check_2 and not ((hasattr)(example, "__fail__")):  #140 (line in Coconut source)
                _coconut_match_check_2 = False  #140 (line in Coconut source)

            if _coconut_match_check_2:  #140 (line in Coconut source)

                    if TYPE_CHECKING:  #140 (line in Coconut source)
                        assert (hasattr)(example, "__fail__")  #140 (line in Coconut source)
                    return _coconut_tail_call(example.__fail__, msg)  #140 (line in Coconut source)

        if not _coconut_match_check_2:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #141 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_sentinel  #141 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #141 (line in Coconut source)
            if TYPE_CHECKING:  #141 (line in Coconut source)
                msg = _coconut_sentinel  #141 (line in Coconut source)
                example = _coconut_sentinel  #141 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("example" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("msg")  #141 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("example")  #141 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_24):  #141 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_23  #141 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_24  #141 (line in Coconut source)
                    if not _coconut_match_kwargs:  #141 (line in Coconut source)
                        _coconut_match_check_2 = True  #141 (line in Coconut source)
            if _coconut_match_check_2:  #141 (line in Coconut source)
                if _coconut_match_set_name_msg is not _coconut_sentinel:  #141 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #141 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #141 (line in Coconut source)
                    example = _coconut_match_set_name_example  #141 (line in Coconut source)

            if _coconut_match_check_2:  #141 (line in Coconut source)

                    return _coconut_tail_call(type(example), error=ValueError(msg))  #141 (line in Coconut source)

        if not _coconut_match_check_2:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #142 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_sentinel  #142 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #142 (line in Coconut source)
            if TYPE_CHECKING:  #142 (line in Coconut source)
                msg = _coconut_sentinel  #142 (line in Coconut source)
                example = _coconut_sentinel  #142 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("msg" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("example" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("msg")  #142 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("example")  #142 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_25  #142 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_26  #142 (line in Coconut source)
                if not _coconut_match_kwargs:  #142 (line in Coconut source)
                    _coconut_match_check_2 = True  #142 (line in Coconut source)
            if _coconut_match_check_2:  #142 (line in Coconut source)
                if _coconut_match_set_name_msg is not _coconut_sentinel:  #142 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #142 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #142 (line in Coconut source)
                    example = _coconut_match_set_name_example  #142 (line in Coconut source)
            if _coconut_match_check_2 and not (example is Expected):  #142 (line in Coconut source)
                _coconut_match_check_2 = False  #142 (line in Coconut source)

            if _coconut_match_check_2:  #142 (line in Coconut source)

                    if TYPE_CHECKING:  #142 (line in Coconut source)
                        assert example is Expected  #142 (line in Coconut source)
                    return _coconut_tail_call(Expected, error=ValueError(msg))  #142 (line in Coconut source)

        if not _coconut_match_check_2:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #143 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #143 (line in Coconut source)
            if TYPE_CHECKING:  #143 (line in Coconut source)
                example = _coconut_sentinel  #143 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 1) != ("example" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("example")  #143 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_27):  #143 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_27  #143 (line in Coconut source)
                    if not _coconut_match_kwargs:  #143 (line in Coconut source)
                        _coconut_match_check_2 = True  #143 (line in Coconut source)
            if _coconut_match_check_2:  #143 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #143 (line in Coconut source)
                    example = _coconut_match_set_name_example  #143 (line in Coconut source)

            if _coconut_match_check_2:  #143 (line in Coconut source)

                    return _coconut_tail_call(rebuild, example, ())  #143 (line in Coconut source)

        if not _coconut_match_check_2:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #144 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut_sentinel  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                msg = _coconut_sentinel  #144 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) == 2) and ("msg" not in _coconut_match_kwargs):  #144 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("msg")  #144 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_match_temp_28  #144 (line in Coconut source)
                if not _coconut_match_kwargs:  #144 (line in Coconut source)
                    _coconut_match_check_2 = True  #144 (line in Coconut source)
            if _coconut_match_check_2:  #144 (line in Coconut source)
                if _coconut_match_set_name_msg is not _coconut_sentinel:  #144 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #144 (line in Coconut source)

            if _coconut_match_check_2:  #144 (line in Coconut source)

                    raise ValueError(msg)  #145 (line in Coconut source)



        if _coconut_match_check_2 is False:  #137 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fail_as:', _coconut_match_args)  #137 (line in Coconut source)




if TYPE_CHECKING:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    def mempty_as(example: T.Any) -> T.Any:  #148 (line in Coconut source)
        """Implementation of mempty at the type of example."""  #148 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #148 (line in Coconut source)
else:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    @_coconut_mark_as_match  #149 (line in Coconut source)
    def mempty_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #148 (line in Coconut source)
        """Implementation of mempty at the type of example."""  #148 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #148 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #148 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #148 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #148 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #148 (line in Coconut source)
        if not _coconut_match_check_3:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #151 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #151 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                example = _coconut_sentinel  #151 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 1) and ((_coconut.len(_coconut_match_args) > 0) != ("example" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("example")  #151 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_29  #151 (line in Coconut source)
                if not _coconut_match_kwargs:  #151 (line in Coconut source)
                    _coconut_match_check_3 = True  #151 (line in Coconut source)
            if _coconut_match_check_3:  #151 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #151 (line in Coconut source)
                    example = _coconut_match_set_name_example  #151 (line in Coconut source)
            if _coconut_match_check_3 and not ((hasattr)(example, "__mempty__")):  #151 (line in Coconut source)
                _coconut_match_check_3 = False  #151 (line in Coconut source)

            if _coconut_match_check_3:  #151 (line in Coconut source)

                    if TYPE_CHECKING:  #151 (line in Coconut source)
                        assert (hasattr)(example, "__mempty__")  #151 (line in Coconut source)
                    return _coconut_tail_call(example.__mempty__)  #151 (line in Coconut source)

        if not _coconut_match_check_3:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #152 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #152 (line in Coconut source)
            if TYPE_CHECKING:  #152 (line in Coconut source)
                example = _coconut_sentinel  #152 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 1) and ((_coconut.len(_coconut_match_args) > 0) != ("example" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("example")  #152 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_30  #152 (line in Coconut source)
                if not _coconut_match_kwargs:  #152 (line in Coconut source)
                    _coconut_match_check_3 = True  #152 (line in Coconut source)
            if _coconut_match_check_3:  #152 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #152 (line in Coconut source)
                    example = _coconut_match_set_name_example  #152 (line in Coconut source)
            if _coconut_match_check_3 and not (example is None or example is type(None)):  #152 (line in Coconut source)
                _coconut_match_check_3 = False  #152 (line in Coconut source)

            if _coconut_match_check_3:  #152 (line in Coconut source)

                    if TYPE_CHECKING:  #152 (line in Coconut source)
                        assert example is None or example is type(None)  #152 (line in Coconut source)
                    return None  #152 (line in Coconut source)

        if not _coconut_match_check_3:  #153 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #153 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #153 (line in Coconut source)
            if TYPE_CHECKING:  #153 (line in Coconut source)
                example = _coconut_sentinel  #153 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 1) and ((_coconut.len(_coconut_match_args) > 0) != ("example" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("example")  #153 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_31  #153 (line in Coconut source)
                if not _coconut_match_kwargs:  #153 (line in Coconut source)
                    _coconut_match_check_3 = True  #153 (line in Coconut source)
            if _coconut_match_check_3:  #153 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #153 (line in Coconut source)
                    example = _coconut_match_set_name_example  #153 (line in Coconut source)
            if _coconut_match_check_3 and not (_is_plain_tuple(example) and not (isinstance)(example, type)):  #153 (line in Coconut source)
                _coconut_match_check_3 = False  #153 (line in Coconut source)

            if _coconut_match_check_3:  #153 (line in Coconut source)

                    if TYPE_CHECKING:  #153 (line in Coconut source)
                        assert _is_plain_tuple(example) and not (isinstance)(example, type)  #153 (line in Coconut source)
                    return tuple((mempty_as(x) for x in example))  #153 (line in Coconut source)

        if not _coconut_match_check_3:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #154 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                example = _coconut_sentinel  #154 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 1) and ((_coconut.len(_coconut_match_args) > 0) != ("example" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("example")  #154 (line in Coconut source)
                if (_function_value)(_coconut_match_temp_32):  #154 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_32  #154 (line in Coconut source)
                    if not _coconut_match_kwargs:  #154 (line in Coconut source)
                        _coconut_match_check_3 = True  #154 (line in Coconut source)
            if _coconut_match_check_3:  #154 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #154 (line in Coconut source)
                    example = _coconut_match_set_name_example  #154 (line in Coconut source)

            if _coconut_match_check_3:  #154 (line in Coconut source)

                    return const(mempty)  #154 (line in Coconut source)

        if not _coconut_match_check_3:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #155 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #155 (line in Coconut source)
            if TYPE_CHECKING:  #155 (line in Coconut source)
                example = _coconut_sentinel  #155 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 1) and ((_coconut.len(_coconut_match_args) > 0) != ("example" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("example")  #155 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_33  #155 (line in Coconut source)
                if not _coconut_match_kwargs:  #155 (line in Coconut source)
                    _coconut_match_check_3 = True  #155 (line in Coconut source)
            if _coconut_match_check_3:  #155 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #155 (line in Coconut source)
                    example = _coconut_match_set_name_example  #155 (line in Coconut source)
            if _coconut_match_check_3 and not (_is_subtype(example, (bool, int, float, complex))):  #155 (line in Coconut source)
                _coconut_match_check_3 = False  #155 (line in Coconut source)

            if _coconut_match_check_3:  #155 (line in Coconut source)

                    if TYPE_CHECKING:  #155 (line in Coconut source)
                        assert _is_subtype(example, (bool, int, float, complex))  #155 (line in Coconut source)
                    raise TypeError("numbers have multiple Monoid instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #156 (line in Coconut source)

        if not _coconut_match_check_3:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #159 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                example = _coconut_sentinel  #159 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 1) and ((_coconut.len(_coconut_match_args) > 0) != ("example" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("example")  #159 (line in Coconut source)
                if (_iterable_like)(_coconut_match_temp_34):  #159 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_34  #159 (line in Coconut source)
                    if not _coconut_match_kwargs:  #159 (line in Coconut source)
                        _coconut_match_check_3 = True  #159 (line in Coconut source)
            if _coconut_match_check_3:  #159 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #159 (line in Coconut source)
                    example = _coconut_match_set_name_example  #159 (line in Coconut source)

            if _coconut_match_check_3:  #159 (line in Coconut source)

                    return _coconut_tail_call(rebuild, example, ())  #159 (line in Coconut source)

        if not _coconut_match_check_3:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #160 (line in Coconut source)
            _coconut_match_set_name_example = _coconut_sentinel  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                example = _coconut_sentinel  #160 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 1) and ((_coconut.len(_coconut_match_args) > 0) != ("example" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("example")  #160 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_35  #160 (line in Coconut source)
                if not _coconut_match_kwargs:  #160 (line in Coconut source)
                    _coconut_match_check_3 = True  #160 (line in Coconut source)
            if _coconut_match_check_3:  #160 (line in Coconut source)
                if _coconut_match_set_name_example is not _coconut_sentinel:  #160 (line in Coconut source)
                    example = _coconut_match_set_name_example  #160 (line in Coconut source)

            if _coconut_match_check_3:  #160 (line in Coconut source)

                    return _coconut_tail_call(_no_instance, "Monoid", example)  #160 (line in Coconut source)



        if _coconut_match_check_3 is False:  #148 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mempty_as:', _coconut_match_args)  #148 (line in Coconut source)




@_coconut_tco  #163 (line in Coconut source)
def empty_as(example: T.Any) -> T.Any:  #163 (line in Coconut source)
    """Implementation of empty (the Alternative identity) at the type of example."""  #164 (line in Coconut source)
    if (hasattr)(example, "__empty__"):  #165 (line in Coconut source)
        return _coconut_tail_call(example.__empty__)  #166 (line in Coconut source)
    if (isinstance)(example, _Iterable) or (issubclass)(_type_of(example), _Iterable):  #167 (line in Coconut source)
        return _coconut_tail_call(rebuild, example, ())  #168 (line in Coconut source)
    _no_instance("Alternative", example)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(empty_as)  #163 (line in Coconut source)


class Pure(_coconut.collections.namedtuple("Pure", ('val',)), Polymorphic):  #172 (line in Coconut source)
    """
    pure(x) before it knows what Applicative it's in;
    resolved using the __pure__ method (see asTypeOf)
    """  #176 (line in Coconut source)

    __slots__ = ()  #172 (line in Coconut source)
    _coconut_is_data = True  #172 (line in Coconut source)
    __match_args__ = ('val',)  #172 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #172 (line in Coconut source)
    def __eq__(self, other):  #172 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #172 (line in Coconut source)
    def __hash__(self):  #172 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #172 (line in Coconut source)
    if not TYPE_CHECKING:  #172 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #172 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #172 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #172 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (val,) = _coconut.data_field_getters(1)  #172 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #172 (line in Coconut source)

    @_coconut_tco  #178 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #178 (line in Coconut source)
        return _coconut_tail_call(pure_as, self.val, example)  #179 (line in Coconut source)


    @_coconut_tco  #181 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #181 (line in Coconut source)
        return _coconut_tail_call(Pure, func(self.val))  #182 (line in Coconut source)


    @_coconut_tco  #184 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #184 (line in Coconut source)
        return _coconut_tail_call(func, self.val)  #185 (line in Coconut source)


    def __call__(self, *args: T.Any, **kwargs: T.Any) -> T.Any:  #187 (line in Coconut source)
        """pure in the function (reader) Applicative ignores its argument"""  #188 (line in Coconut source)
        return self.val  #189 (line in Coconut source)


    def __repr__(self) -> str:  #191 (line in Coconut source)
        return "pure(" + repr(self.val) + ")"  #192 (line in Coconut source)



class Fail(_coconut.collections.namedtuple("Fail", ('msg',)), Polymorphic):  #195 (line in Coconut source)
    """
    fail(msg) before it knows what MonadFail it's in;
    resolved using the __fail__ method (see asTypeOf)
    """  #199 (line in Coconut source)

    __slots__ = ()  #195 (line in Coconut source)
    _coconut_is_data = True  #195 (line in Coconut source)
    __match_args__ = ('msg',)  #195 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #195 (line in Coconut source)
    def __eq__(self, other):  #195 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #195 (line in Coconut source)
    def __hash__(self):  #195 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #195 (line in Coconut source)
    if not TYPE_CHECKING:  #195 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #195 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #195 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #195 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #195 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #195 (line in Coconut source)

    @_coconut_tco  #201 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #201 (line in Coconut source)
        return _coconut_tail_call(fail_as, self.msg, example)  #202 (line in Coconut source)


    def __bool__(self) -> bool:  #204 (line in Coconut source)
        return False  #204 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #206 (line in Coconut source)
        return self  #206 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #208 (line in Coconut source)
        return self  #208 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #210 (line in Coconut source)
        return ()  #210 (line in Coconut source)


    def __repr__(self) -> str:  #212 (line in Coconut source)
        return "fail(" + repr(self.msg) + ")"  #213 (line in Coconut source)



class Deferred(_coconut.collections.namedtuple("Deferred", ('inner', 'op')), Polymorphic):  #216 (line in Coconut source)
    """
    The result of fmap or bind on a placeholder that can't be applied until
    the placeholder's type is known (like lift(m) or liftIO(io)); resolving
    it resolves inner and then applies op.
    """  #221 (line in Coconut source)

    __slots__ = ()  #216 (line in Coconut source)
    _coconut_is_data = True  #216 (line in Coconut source)
    __match_args__ = ('inner', 'op')  #216 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #216 (line in Coconut source)
    def __eq__(self, other):  #216 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #216 (line in Coconut source)
    def __hash__(self):  #216 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #216 (line in Coconut source)
    if not TYPE_CHECKING:  #216 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #216 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #216 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #216 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner, op,) = _coconut.data_field_getters(2)  #216 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #216 (line in Coconut source)

    @_coconut_tco  #223 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #223 (line in Coconut source)
        return _coconut_tail_call(self.op, (asTypeOf)(self.inner, example))  #224 (line in Coconut source)


    @_coconut_tco  #226 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #226 (line in Coconut source)
        return _coconut_tail_call(Deferred, self, _coconut_partial(fmap, func))  #227 (line in Coconut source)


    @_coconut_tco  #229 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #229 (line in Coconut source)
        return _coconut_tail_call(Deferred, self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #230 (line in Coconut source)


    def __repr__(self) -> str:  #232 (line in Coconut source)
        return "<deferred " + repr(self.inner) + ">"  #232 (line in Coconut source)



class Lift(_coconut.collections.namedtuple("Lift", ('m',)), Polymorphic):  #235 (line in Coconut source)
    """
    lift(m) before it knows what monad transformer it's lifting into;
    resolved using the __lift__ method (see asTypeOf)
    """  #239 (line in Coconut source)

    __slots__ = ()  #235 (line in Coconut source)
    _coconut_is_data = True  #235 (line in Coconut source)
    __match_args__ = ('m',)  #235 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #235 (line in Coconut source)
    def __eq__(self, other):  #235 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #235 (line in Coconut source)
    def __hash__(self):  #235 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #235 (line in Coconut source)
    if not TYPE_CHECKING:  #235 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #235 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #235 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #235 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #235 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #235 (line in Coconut source)

    @_coconut_tco  #241 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #241 (line in Coconut source)
        if (hasattr)(example, "__lift__"):  #242 (line in Coconut source)
            return _coconut_tail_call(example.__lift__, self.m)  #242 (line in Coconut source)
        return _coconut_tail_call(_no_instance, "MonadTrans", example)  #242 (line in Coconut source)


    @_coconut_tco  #244 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #244 (line in Coconut source)
        return _coconut_tail_call(Deferred, self, _coconut_partial(fmap, func))  #245 (line in Coconut source)


    @_coconut_tco  #247 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #247 (line in Coconut source)
        return _coconut_tail_call(Deferred, self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #248 (line in Coconut source)


    def __repr__(self) -> str:  #250 (line in Coconut source)
        return "lift(" + repr(self.m) + ")"  #250 (line in Coconut source)



class LiftIO(_coconut.collections.namedtuple("LiftIO", ('io',)), Polymorphic):  #253 (line in Coconut source)
    """
    liftIO(io) before it knows what monad it's lifting into;
    resolved using the __liftIO__ method (see asTypeOf)
    """  #257 (line in Coconut source)

    __slots__ = ()  #253 (line in Coconut source)
    _coconut_is_data = True  #253 (line in Coconut source)
    __match_args__ = ('io',)  #253 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #253 (line in Coconut source)
    def __eq__(self, other):  #253 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #253 (line in Coconut source)
    def __hash__(self):  #253 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #253 (line in Coconut source)
    if not TYPE_CHECKING:  #253 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #253 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #253 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #253 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (io,) = _coconut.data_field_getters(1)  #253 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #253 (line in Coconut source)

    @_coconut_tco  #259 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #259 (line in Coconut source)
        if (hasattr)(example, "__liftIO__"):  #260 (line in Coconut source)
            return _coconut_tail_call(example.__liftIO__, self.io)  #260 (line in Coconut source)
        return _coconut_tail_call(_no_instance, "MonadIO", example)  #260 (line in Coconut source)


    @_coconut_tco  #262 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #262 (line in Coconut source)
        return _coconut_tail_call(Deferred, self, _coconut_partial(fmap, func))  #263 (line in Coconut source)


    @_coconut_tco  #265 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #265 (line in Coconut source)
        return _coconut_tail_call(Deferred, self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #266 (line in Coconut source)


    def __repr__(self) -> str:  #268 (line in Coconut source)
        return "liftIO(" + repr(self.io) + ")"  #268 (line in Coconut source)



@_coconut_tco  #271 (line in Coconut source)
def lift(m: T.Any) -> T.Any:  #271 (line in Coconut source)
    """
    lift :: (MonadTrans t, Monad m) => m a -> t m a
    -- lift is overridden by the static __lift__ method of monad transformers
    """  #275 (line in Coconut source)
    return _coconut_tail_call(Lift, m)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lift)  #271 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def liftIO(io: T.Any) -> T.Any:  #279 (line in Coconut source)
    """
    liftIO :: MonadIO m => IO a -> m a
    -- liftIO is overridden by the static __liftIO__ method (which IO and
    --  the monad transformers define)
    """  #284 (line in Coconut source)
    return _coconut_tail_call(LiftIO, io)  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftIO)  #279 (line in Coconut source)


class Mempty(_coconut.collections.namedtuple("Mempty", ()), Polymorphic):  #288 (line in Coconut source)
    """
    mempty before it knows what Monoid it's in;
    resolved using the __mempty__ method (see asTypeOf)
    """  #292 (line in Coconut source)

    __slots__ = ()  #288 (line in Coconut source)
    _coconut_is_data = True  #288 (line in Coconut source)
    __match_args__ = ()  #288 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #288 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #288 (line in Coconut source)
    def __eq__(self, other):  #288 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #288 (line in Coconut source)
    def __hash__(self):  #288 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #288 (line in Coconut source)
    if not TYPE_CHECKING:  #288 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #288 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #288 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #288 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #288 (line in Coconut source)

    @_coconut_tco  #294 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #294 (line in Coconut source)
        return _coconut_tail_call(mempty_as, example)  #295 (line in Coconut source)


    def __mappend__(self, other: T.Any) -> T.Any:  #297 (line in Coconut source)
        return other  #297 (line in Coconut source)


    def __repr__(self) -> str:  #299 (line in Coconut source)
        return "mempty"  #299 (line in Coconut source)



class Empty(_coconut.collections.namedtuple("Empty", ()), Polymorphic):  #302 (line in Coconut source)
    """
    empty before it knows what Alternative it's in;
    resolved using the __empty__ method (see asTypeOf)
    """  #306 (line in Coconut source)

    __slots__ = ()  #302 (line in Coconut source)
    _coconut_is_data = True  #302 (line in Coconut source)
    __match_args__ = ()  #302 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #302 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #302 (line in Coconut source)
    def __eq__(self, other):  #302 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #302 (line in Coconut source)
    def __hash__(self):  #302 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #302 (line in Coconut source)
    if not TYPE_CHECKING:  #302 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #302 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #302 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #302 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #302 (line in Coconut source)

    @_coconut_tco  #308 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #308 (line in Coconut source)
        return _coconut_tail_call(empty_as, example)  #309 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #311 (line in Coconut source)
        return self  #311 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #313 (line in Coconut source)
        return self  #313 (line in Coconut source)


    def __alt__(self, other: T.Any) -> T.Any:  #315 (line in Coconut source)
        return other  #315 (line in Coconut source)


    def __repr__(self) -> str:  #317 (line in Coconut source)
        return "empty"  #317 (line in Coconut source)


#: mempty :: Monoid a => a

mempty: T.Any = Mempty()  #321 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #321 (line in Coconut source)

#: empty :: Alternative f => f a
empty: T.Any = Empty()  #324 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #324 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def pure(x: T.Any) -> T.Any:  #327 (line in Coconut source)
    """
    pure :: Applicative f => a -> f a
    -- pure is overridden by the __pure__ method;
    --  until it meets a value of a concrete Applicative,
    --  pure(x) is a placeholder that acts like any Applicative
    """  #333 (line in Coconut source)
    return _coconut_tail_call(Pure, x)  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pure)  #327 (line in Coconut source)


return_ = pure  #337 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def fail(msg: str) -> T.Any:  #340 (line in Coconut source)
    """
    fail :: MonadFail m => String -> m a
    -- fail is overridden by the __fail__ method
    """  #344 (line in Coconut source)
    return _coconut_tail_call(Fail, msg)  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fail)  #340 (line in Coconut source)


_RESOLUTION_LIMIT = 8  #348 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def _resolve(x: T.Any, y: T.Any, depth: int=0) -> T.Any:  #351 (line in Coconut source)
    def _coconut_mock_0(x, y, depth=_coconut_sentinel):  # type: (...) -> _coconut.typing.Any  #351 (line in Coconut source)
        if depth is _coconut_sentinel: depth = _coconut_recursive_func_0._coconut_tco_func.__defaults__[0]  # type: ignore  #351 (line in Coconut source)
        return (x, y, depth,)  #351 (line in Coconut source)
    while True:  #351 (line in Coconut source)
        if depth < _RESOLUTION_LIMIT and (isinstance)(x, Polymorphic) and not (isinstance)(y, Polymorphic):  #352 (line in Coconut source)
            try:  #353 (line in Coconut source)
                _coconut_tre_check_0 = _resolve is _coconut_recursive_func_0  #353 (line in Coconut source)
            except _coconut.NameError:  #353 (line in Coconut source)
                _coconut_tre_check_0 = False  #353 (line in Coconut source)
            if _coconut_tre_check_0:  #353 (line in Coconut source)
                (x, y, depth,) = _coconut_mock_0(x.resolve_as(y), y, depth + 1)  #353 (line in Coconut source)
                continue  #353 (line in Coconut source)
            else:  #353 (line in Coconut source)
                return _coconut_tail_call(_resolve, x.resolve_as(y), y, depth + 1)  #353 (line in Coconut source)

        return x  #354 (line in Coconut source)
        return None  #351 (line in Coconut source)


_coconut_recursive_func_0 = _resolve  #351 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolve)  #351 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #357 (line in Coconut source)

@_coconut_tco  #357 (line in Coconut source)
def asTypeOf(x: _coconut_typevar_A_0, y: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #357 (line in Coconut source)
    """
    asTypeOf :: a -> a -> a
    -- asTypeOf(x, y) is x, but with the placeholders pure(...), fail(...),
    --  mempty, and empty resolved to the type of y
    """  #362 (line in Coconut source)
    return _coconut_tail_call(_resolve, x, y)  #363 (line in Coconut source)


# Functor:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asTypeOf)  #357 (line in Coconut source)


_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #369 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #369 (line in Coconut source)
class SupportsFmap(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #369 (line in Coconut source)
    """Anything with an __fmap__ method."""  #370 (line in Coconut source)
    def __fmap__(self, func: _coconut_typevar_F_0) -> _coconut_typevar_R_0:  #371 (line in Coconut source)
        return bot  #371 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #371 (line in Coconut source)

if TYPE_CHECKING:  #374 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #374 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #374 (line in Coconut source)
    _coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #374 (line in Coconut source)
    _coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #374 (line in Coconut source)
    @_coconut.typing.overload  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    def fmap(func: _coconut_typevar_F_1, obj: SupportsFmap[_coconut_typevar_F_1, _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #374 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #374 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #374 (line in Coconut source)
    @_coconut.typing.overload  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0], obj: _coconut.typing.Sequence[_coconut_typevar_A_1]) -> _coconut.typing.Sequence[_coconut_typevar_B_0]:  #374 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #374 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #374 (line in Coconut source)
    @_coconut.typing.overload  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[str], str], obj: str) -> str:  #374 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #374 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #374 (line in Coconut source)
    @_coconut.typing.overload  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0], obj: T.Tuple[_coconut_typevar_A_1, ...]) -> T.Tuple[_coconut_typevar_B_0, ...]:  #374 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #374 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #374 (line in Coconut source)
    @_coconut.typing.overload  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0], obj: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> _coconut.typing.Iterable[_coconut_typevar_B_0]:  #374 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #374 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #374 (line in Coconut source)
    @_coconut.typing.overload  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    def fmap(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0], obj: _coconut.typing.Callable[..., _coconut_typevar_A_1]) -> _coconut.typing.Callable[..., _coconut_typevar_B_0]:  #374 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #374 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #374 (line in Coconut source)
    @_coconut.typing.overload  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    def fmap(func: T.Any, obj: T.Any) -> T.Any:  #374 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #374 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    def fmap(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #374 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #374 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #374 (line in Coconut source)
else:  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    @_coconut_mark_as_match  #379 (line in Coconut source)
    def fmap(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #374 (line in Coconut source)
        """
    fmap :: Functor f => (a -> b) -> f a -> f b
    -- fmap is overridden by the __fmap__ method; it extends Coconut's
    --  built-in fmap with the function instance, where fmap is composition
    """  #374 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #374 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #374 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #374 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #374 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #374 (line in Coconut source)
        if not _coconut_match_check_4:  #387 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #387 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #387 (line in Coconut source)
            _coconut_match_set_name_obj = _coconut_sentinel  #387 (line in Coconut source)
            if TYPE_CHECKING:  #387 (line in Coconut source)
                func = _coconut_sentinel  #387 (line in Coconut source)
                obj = _coconut_sentinel  #387 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("obj" in _coconut_match_kwargs)):  #387 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("func")  #387 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("obj")  #387 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_37):  #387 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_36  #387 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_37  #387 (line in Coconut source)
                    if not _coconut_match_kwargs:  #387 (line in Coconut source)
                        _coconut_match_check_4 = True  #387 (line in Coconut source)
            if _coconut_match_check_4:  #387 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #387 (line in Coconut source)
                    func = _coconut_match_set_name_func  #387 (line in Coconut source)
                if _coconut_match_set_name_obj is not _coconut_sentinel:  #387 (line in Coconut source)
                    obj = _coconut_match_set_name_obj  #387 (line in Coconut source)
            if _coconut_match_check_4 and not (not (hasattr)(obj, "__fmap__")):  #387 (line in Coconut source)
                _coconut_match_check_4 = False  #387 (line in Coconut source)
# (a String is a list of Chars, so this gives back a str only for Char results,
            if _coconut_match_check_4:  #387 (line in Coconut source)

                    if TYPE_CHECKING:  #387 (line in Coconut source)
                        assert not (hasattr)(obj, "__fmap__")  #387 (line in Coconut source)
                    return _coconut_tail_call(_coconut_forward_compose, obj, func)  #387 (line in Coconut source)

#  where Coconut's fmap would join longer strs or raise on anything else)

        if not _coconut_match_check_4:  #390 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #390 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #390 (line in Coconut source)
            _coconut_match_set_name_obj = _coconut_sentinel  #390 (line in Coconut source)
            if TYPE_CHECKING:  #390 (line in Coconut source)
                func = _coconut_sentinel  #390 (line in Coconut source)
                obj = _coconut_sentinel  #390 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("obj" in _coconut_match_kwargs)):  #390 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("func")  #390 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("obj")  #390 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_39, (str, bytes, bytearray)):  #390 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_38  #390 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_39  #390 (line in Coconut source)
                    if not _coconut_match_kwargs:  #390 (line in Coconut source)
                        _coconut_match_check_4 = True  #390 (line in Coconut source)
            if _coconut_match_check_4:  #390 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #390 (line in Coconut source)
                    func = _coconut_match_set_name_func  #390 (line in Coconut source)
                if _coconut_match_set_name_obj is not _coconut_sentinel:  #390 (line in Coconut source)
                    obj = _coconut_match_set_name_obj  #390 (line in Coconut source)
# (Coconut's fmap maps a Mapping's items and rebuilds it; Haskell's maps its values)
            if _coconut_match_check_4:  #390 (line in Coconut source)

                    return _coconut_tail_call(rebuild, obj, map(func, obj))  #390 (line in Coconut source)


        if not _coconut_match_check_4:  #392 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #392 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #392 (line in Coconut source)
            _coconut_match_set_name_obj = _coconut_sentinel  #392 (line in Coconut source)
            if TYPE_CHECKING:  #392 (line in Coconut source)
                func = _coconut_sentinel  #392 (line in Coconut source)
                obj = _coconut_sentinel  #392 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("obj" in _coconut_match_kwargs)):  #392 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("func")  #392 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("obj")  #392 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_41, _Mapping):  #392 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_40  #392 (line in Coconut source)
                    _coconut_match_set_name_obj = _coconut_match_temp_41  #392 (line in Coconut source)
                    if not _coconut_match_kwargs:  #392 (line in Coconut source)
                        _coconut_match_check_4 = True  #392 (line in Coconut source)
            if _coconut_match_check_4:  #392 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #392 (line in Coconut source)
                    func = _coconut_match_set_name_func  #392 (line in Coconut source)
                if _coconut_match_set_name_obj is not _coconut_sentinel:  #392 (line in Coconut source)
                    obj = _coconut_match_set_name_obj  #392 (line in Coconut source)
            if _coconut_match_check_4 and not (not (hasattr)(obj, "__fmap__")):  #392 (line in Coconut source)
                _coconut_match_check_4 = False  #392 (line in Coconut source)

            if _coconut_match_check_4:  #392 (line in Coconut source)

                    if TYPE_CHECKING:  #392 (line in Coconut source)
                        assert not (hasattr)(obj, "__fmap__")  #392 (line in Coconut source)
                    if TYPE_CHECKING:  #393 (line in Coconut source)
                        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #393 (line in Coconut source)
                    else:  #393 (line in Coconut source)
                        @_coconut_mark_as_match  #393 (line in Coconut source)
                        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #393 (line in Coconut source)
                            _coconut_match_check_5 = False  #393 (line in Coconut source)
                            _coconut_match_temp_42 = False  #393 (line in Coconut source)
                            _coconut_match_set_name_k = _coconut_sentinel  #393 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_sentinel  #393 (line in Coconut source)
                            if TYPE_CHECKING:  #393 (line in Coconut source)
                                k = _coconut_sentinel  #393 (line in Coconut source)
                                v = _coconut_sentinel  #393 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #393 (line in Coconut source)
                            if _coconut_match_first_arg is not _coconut_sentinel:  #393 (line in Coconut source)
                                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #393 (line in Coconut source)
                            if _coconut.len(_coconut_match_args) == 1:  #393 (line in Coconut source)
                                _coconut_match_temp_43 = _coconut_match_args[0]  #393 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_43, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_43, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_43) == 2):  #393 (line in Coconut source)
                                    _coconut_match_temp_42 = _coconut.isinstance(_coconut_match_temp_43, _coconut.str_like_types)  #393 (line in Coconut source)
                                    _coconut_match_set_name_k = _coconut_match_temp_43[0]  #393 (line in Coconut source)
                                    _coconut_match_set_name_v = _coconut_match_temp_43[1]  #393 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #393 (line in Coconut source)
                                        _coconut_match_check_5 = True  #393 (line in Coconut source)
                            if _coconut_match_check_5:  #393 (line in Coconut source)
                                if _coconut_match_set_name_k is not _coconut_sentinel:  #393 (line in Coconut source)
                                    k = _coconut_match_set_name_k  #393 (line in Coconut source)
                                if _coconut_match_set_name_v is not _coconut_sentinel:  #393 (line in Coconut source)
                                    v = _coconut_match_set_name_v  #393 (line in Coconut source)
                            if _coconut_match_check_5 and (_coconut_match_temp_42):  #393 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, obj `isinstance` _Mapping if not obj `hasattr` "__fmap__") = _builtin_fmap((def ((k, v)) => (k, func(v))), obj)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #393 (line in Coconut source)
                            if _coconut_match_check_5 is False:  #393 (line in Coconut source)
                                raise _coconut_FunctionMatchError('case(func, obj `isinstance` _Mapping if not obj `hasattr` "__fmap__") = _builtin_fmap((def ((k, v)) => (k, func(v))), obj)', _coconut_match_args)  #393 (line in Coconut source)
                            return (k, func(v))  #393 (line in Coconut source)

                    return _coconut_tail_call(_builtin_fmap, (((lambda _coconut_lambda_arg_0: ([((k, func(v))) for [k, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), obj)  #392 (line in Coconut source)

        if not _coconut_match_check_4:  #393 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #393 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #393 (line in Coconut source)
            _coconut_match_set_name_obj = _coconut_sentinel  #393 (line in Coconut source)
            if TYPE_CHECKING:  #393 (line in Coconut source)
                func = _coconut_sentinel  #393 (line in Coconut source)
                obj = _coconut_sentinel  #393 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("obj" in _coconut_match_kwargs)):  #393 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("func")  #393 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("obj")  #393 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_44  #393 (line in Coconut source)
                _coconut_match_set_name_obj = _coconut_match_temp_45  #393 (line in Coconut source)
                if not _coconut_match_kwargs:  #393 (line in Coconut source)
                    _coconut_match_check_4 = True  #393 (line in Coconut source)
            if _coconut_match_check_4:  #393 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #393 (line in Coconut source)
                    func = _coconut_match_set_name_func  #393 (line in Coconut source)
                if _coconut_match_set_name_obj is not _coconut_sentinel:  #393 (line in Coconut source)
                    obj = _coconut_match_set_name_obj  #393 (line in Coconut source)

            if _coconut_match_check_4:  #393 (line in Coconut source)

                    return _coconut_tail_call(_builtin_fmap, func, obj)  #393 (line in Coconut source)



        if _coconut_match_check_4 is False:  #374 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\fmap[A, B, R, F]:', _coconut_match_args)  #374 (line in Coconut source)




def fmapConst(x: T.Any, obj: T.Any) -> T.Any:  #396 (line in Coconut source)
    """
    fmapConst :: Functor f => a -> f b -> f a
    fmapConst = (<$)
    """  #400 (line in Coconut source)
    return fmap(const(x), obj)  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConst)  #396 (line in Coconut source)


def fmapFlipped(obj: T.Any, func: T.Any) -> T.Any:  #404 (line in Coconut source)
    """
    import Data.Functor
    fmapFlipped :: Functor f => f a -> (a -> b) -> f b
    fmapFlipped = (<&>)
    """  #409 (line in Coconut source)
    return fmap(func, obj)  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapFlipped)  #404 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def fmapConstFlipped(obj: T.Any, x: T.Any) -> T.Any:  #413 (line in Coconut source)
    """
    import Data.Functor
    fmapConstFlipped :: Functor f => f a -> b -> f b
    fmapConstFlipped = ($>)
    """  #418 (line in Coconut source)
    return _coconut_tail_call(fmapConst, x, obj)  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fmapConstFlipped)  #413 (line in Coconut source)


@_coconut_tco  #422 (line in Coconut source)
def void(obj: T.Any) -> T.Any:  #422 (line in Coconut source)
    """
    import Data.Functor
    void :: Functor f => f a -> f ()
    """  #426 (line in Coconut source)
    return _coconut_tail_call(fmapConst, (), obj)  #427 (line in Coconut source)


# Applicative:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(void)  #422 (line in Coconut source)


@_coconut_tco  #433 (line in Coconut source)
def ap(fs: T.Any, xs: T.Any) -> T.Any:  #433 (line in Coconut source)
    """
    ap :: Applicative f => f (a -> b) -> f a -> f b
    ap = (<*>)
    -- ap is overridden by the __ap__ method;
    --  the default implementation uses bind and fmap
    """  #439 (line in Coconut source)
    resolved_fs = (asTypeOf)(fs, xs)  #440 (line in Coconut source)
    resolved_xs = (asTypeOf)(xs, resolved_fs)  #441 (line in Coconut source)
    if (hasattr)(resolved_fs, "__ap__"):  #442 (line in Coconut source)
        return _coconut_tail_call(resolved_fs.__ap__, resolved_xs)  #443 (line in Coconut source)
    return _coconut_tail_call((bind), resolved_fs, (lambda f: fmap(f, resolved_xs)))  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ap)  #433 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #447 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #447 (line in Coconut source)

def liftA(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_1], xs: T.Any) -> T.Any:  #447 (line in Coconut source)
    """
    liftA :: Applicative f => (a -> b) -> f a -> f b
    """  #450 (line in Coconut source)
    return fmap(func, xs)  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA)  #447 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #454 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #454 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #454 (line in Coconut source)

@_coconut_tco  #454 (line in Coconut source)
def liftA2(func: _coconut.typing.Callable[[_coconut_typevar_A_3, _coconut_typevar_B_2], _coconut_typevar_C_0], xs: T.Any, ys: T.Any) -> T.Any:  #454 (line in Coconut source)
    """
    liftA2 :: Applicative f => (a -> b -> c) -> f a -> f b -> f c
    -- func should be a two-argument (uncurried) function
    """  #458 (line in Coconut source)
    return _coconut_tail_call((ap), fmap(_coconut_partial(_coconut_partial, func), xs), ys)  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA2)  #454 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #462 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #462 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #462 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #462 (line in Coconut source)

@_coconut_tco  #462 (line in Coconut source)
def liftA3(func: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_B_3, _coconut_typevar_C_1], _coconut_typevar_D_0], xs: T.Any, ys: T.Any, zs: T.Any) -> T.Any:  #462 (line in Coconut source)
    """
    liftA3 :: Applicative f => (a -> b -> c -> d) -> f a -> f b -> f c -> f d
    """  #465 (line in Coconut source)
    return _coconut_tail_call((ap), (ap)(fmap(lambda x: lambda y: lambda z: func(x, y, z), xs), ys), zs)  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftA3)  #462 (line in Coconut source)


@_coconut_tco  #469 (line in Coconut source)
def seqAr(xs: T.Any, ys: T.Any) -> T.Any:  #469 (line in Coconut source)
    """
    seqAr :: Applicative f => f a -> f b -> f b
    seqAr = (*>)
    """  #473 (line in Coconut source)
    return _coconut_tail_call(liftA2, lambda _, y: y, xs, ys)  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAr)  #469 (line in Coconut source)


@_coconut_tco  #477 (line in Coconut source)
def seqAl(xs: T.Any, ys: T.Any) -> T.Any:  #477 (line in Coconut source)
    """
    seqAl :: Applicative f => f a -> f b -> f a
    seqAl = (<*)
    """  #481 (line in Coconut source)
    return _coconut_tail_call(liftA2, lambda x, _: x, xs, ys)  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqAl)  #477 (line in Coconut source)


@_coconut_tco  #485 (line in Coconut source)
def _apply_to(x: T.Any, f: T.Any) -> T.Any:  #485 (line in Coconut source)
    return _coconut_tail_call(f, x)  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apply_to)  #485 (line in Coconut source)


@_coconut_tco  #488 (line in Coconut source)
def apFlipped(xs: T.Any, fs: T.Any) -> T.Any:  #488 (line in Coconut source)
    """
    apFlipped :: Applicative f => f a -> f (a -> b) -> f b
    apFlipped = (<**>)
    """  #492 (line in Coconut source)
    return _coconut_tail_call(liftA2, _apply_to, xs, fs)  #493 (line in Coconut source)


# Monad:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(apFlipped)  #488 (line in Coconut source)


_coconut_typevar_F_2 = _coconut.typing.TypeVar("_coconut_typevar_F_2", infer_variance=True)  #499 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #499 (line in Coconut source)
class SupportsBind(T.Protocol, _coconut.typing.Generic[_coconut_typevar_F_2, _coconut_typevar_R_2]):  #499 (line in Coconut source)
    """Anything with a __bind__ method."""  #500 (line in Coconut source)
    def __bind__(self, func: _coconut_typevar_F_2) -> _coconut_typevar_R_2:  #501 (line in Coconut source)
        return bot  #501 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #501 (line in Coconut source)

def _flat_items(m: T.Any, func: T.Any) -> T.Iterator[T.Any]:  #504 (line in Coconut source)
    return (y for x in m for y in (_foldable_items)(((asTypeOf)(func(x), m))))  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat_items)  #504 (line in Coconut source)


@_coconut_tco  #508 (line in Coconut source)
def _foldable_items(xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #508 (line in Coconut source)
    if (hasattr)(xs, "__toList__"):  #509 (line in Coconut source)
        return _coconut_tail_call(xs.__toList__)  #509 (line in Coconut source)
    return xs  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_foldable_items)  #508 (line in Coconut source)


def _is_polymorphic_monad(m: T.Any) -> bool:  #512 (line in Coconut source)
    return (isinstance)(m, Polymorphic) and (hasattr)(m, "__bind__")  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_polymorphic_monad)  #512 (line in Coconut source)


if TYPE_CHECKING:  #516 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #516 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #516 (line in Coconut source)
    _coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #516 (line in Coconut source)
    _coconut_typevar_F_3 = _coconut.typing.TypeVar("_coconut_typevar_F_3", infer_variance=True)  #516 (line in Coconut source)
    @_coconut.typing.overload  #516 (line in Coconut source)
    @_coconut_tco  #516 (line in Coconut source)
    def bind(m: SupportsBind[_coconut_typevar_F_3, _coconut_typevar_R_3], func: _coconut_typevar_F_3) -> _coconut_typevar_R_3:  #516 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #516 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #516 (line in Coconut source)
    @_coconut.typing.overload  #516 (line in Coconut source)
    @_coconut_tco  #516 (line in Coconut source)
    def bind(m: _coconut.typing.Sequence[_coconut_typevar_A_5], func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut.typing.Sequence[_coconut_typevar_B_4]]) -> _coconut.typing.Sequence[_coconut_typevar_B_4]:  #516 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #516 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #516 (line in Coconut source)
    @_coconut.typing.overload  #516 (line in Coconut source)
    @_coconut_tco  #516 (line in Coconut source)
    def bind(m: T.Tuple[_coconut_typevar_A_5, ...], func: _coconut.typing.Callable[[_coconut_typevar_A_5], T.Tuple[_coconut_typevar_B_4, ...]]) -> T.Tuple[_coconut_typevar_B_4, ...]:  #516 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #516 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #516 (line in Coconut source)
    @_coconut.typing.overload  #516 (line in Coconut source)
    @_coconut_tco  #516 (line in Coconut source)
    def bind(m: T.Any, func: T.Any) -> T.Any:  #516 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #516 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #516 (line in Coconut source)
    @_coconut_tco  #516 (line in Coconut source)
    def bind(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #516 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #516 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #516 (line in Coconut source)
else:  #516 (line in Coconut source)
    @_coconut_tco  #516 (line in Coconut source)
    @_coconut_mark_as_match  #523 (line in Coconut source)
    def bind(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #516 (line in Coconut source)
        """
    bind :: Monad m => m a -> (a -> m b) -> m b
    bind = (>>=)
    -- bind is overridden by the __bind__ method (or, alternatively, by
    --  defining __join__ and __fmap__); the default instances are those
    --  for lists (and other iterables) and functions
    """  #516 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #516 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #516 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #516 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #516 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #516 (line in Coconut source)
        if not _coconut_match_check_6:  #528 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #528 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #528 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #528 (line in Coconut source)
            if TYPE_CHECKING:  #528 (line in Coconut source)
                m = _coconut_sentinel  #528 (line in Coconut source)
                func = _coconut_sentinel  #528 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("func" in _coconut_match_kwargs)):  #528 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("m")  #528 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("func")  #528 (line in Coconut source)
                if (_is_polymorphic_monad)(_coconut_match_temp_46):  #528 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_46  #528 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_47  #528 (line in Coconut source)
                    if not _coconut_match_kwargs:  #528 (line in Coconut source)
                        _coconut_match_check_6 = True  #528 (line in Coconut source)
            if _coconut_match_check_6:  #528 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #528 (line in Coconut source)
                    m = _coconut_match_set_name_m  #528 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #528 (line in Coconut source)
                    func = _coconut_match_set_name_func  #528 (line in Coconut source)
# (the other cases resolve func's placeholders, like pure(x), against m)
            if _coconut_match_check_6:  #528 (line in Coconut source)

                    return _coconut_tail_call(m.__bind__, func)  #528 (line in Coconut source)


        if not _coconut_match_check_6:  #530 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #530 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #530 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #530 (line in Coconut source)
            if TYPE_CHECKING:  #530 (line in Coconut source)
                m = _coconut_sentinel  #530 (line in Coconut source)
                func = _coconut_sentinel  #530 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("func" in _coconut_match_kwargs)):  #530 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("m")  #530 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("func")  #530 (line in Coconut source)
                if (hasattr)(_coconut_match_temp_48, "__bind__"):  #530 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_48  #530 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_49  #530 (line in Coconut source)
                    if not _coconut_match_kwargs:  #530 (line in Coconut source)
                        _coconut_match_check_6 = True  #530 (line in Coconut source)
            if _coconut_match_check_6:  #530 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #530 (line in Coconut source)
                    m = _coconut_match_set_name_m  #530 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #530 (line in Coconut source)
                    func = _coconut_match_set_name_func  #530 (line in Coconut source)

            if _coconut_match_check_6:  #530 (line in Coconut source)

                    return _coconut_tail_call(m.__bind__, _coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)))  #530 (line in Coconut source)

        if not _coconut_match_check_6:  #531 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #531 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #531 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #531 (line in Coconut source)
            if TYPE_CHECKING:  #531 (line in Coconut source)
                m = _coconut_sentinel  #531 (line in Coconut source)
                func = _coconut_sentinel  #531 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("func" in _coconut_match_kwargs)):  #531 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("m")  #531 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("func")  #531 (line in Coconut source)
                if (hasattr)(_coconut_match_temp_50, "__join__"):  #531 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_50  #531 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_51  #531 (line in Coconut source)
                    if not _coconut_match_kwargs:  #531 (line in Coconut source)
                        _coconut_match_check_6 = True  #531 (line in Coconut source)
            if _coconut_match_check_6:  #531 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #531 (line in Coconut source)
                    m = _coconut_match_set_name_m  #531 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #531 (line in Coconut source)
                    func = _coconut_match_set_name_func  #531 (line in Coconut source)

            if _coconut_match_check_6:  #531 (line in Coconut source)

                    return _coconut_tail_call(_builtin_fmap(_coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)), m).__join__)  #531 (line in Coconut source)

        if not _coconut_match_check_6:  #532 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #532 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #532 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #532 (line in Coconut source)
            if TYPE_CHECKING:  #532 (line in Coconut source)
                m = _coconut_sentinel  #532 (line in Coconut source)
                func = _coconut_sentinel  #532 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("func" in _coconut_match_kwargs)):  #532 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("m")  #532 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("func")  #532 (line in Coconut source)
                if (is_expected)(_coconut_match_temp_52):  #532 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_52  #532 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_53  #532 (line in Coconut source)
                    if not _coconut_match_kwargs:  #532 (line in Coconut source)
                        _coconut_match_check_6 = True  #532 (line in Coconut source)
            if _coconut_match_check_6:  #532 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #532 (line in Coconut source)
                    m = _coconut_match_set_name_m  #532 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #532 (line in Coconut source)
                    func = _coconut_match_set_name_func  #532 (line in Coconut source)

            if _coconut_match_check_6:  #532 (line in Coconut source)

                    return _coconut_tail_call(m.and_then, _coconut_base_compose(func, (_coconut_complex_partial(asTypeOf, {1: m}, 2, ()), 0, False)))  #532 (line in Coconut source)

        if not _coconut_match_check_6:  #533 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #533 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #533 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #533 (line in Coconut source)
            if TYPE_CHECKING:  #533 (line in Coconut source)
                m = _coconut_sentinel  #533 (line in Coconut source)
                func = _coconut_sentinel  #533 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("func" in _coconut_match_kwargs)):  #533 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("m")  #533 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("func")  #533 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_54):  #533 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_54  #533 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_55  #533 (line in Coconut source)
                    if not _coconut_match_kwargs:  #533 (line in Coconut source)
                        _coconut_match_check_6 = True  #533 (line in Coconut source)
            if _coconut_match_check_6:  #533 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #533 (line in Coconut source)
                    m = _coconut_match_set_name_m  #533 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #533 (line in Coconut source)
                    func = _coconut_match_set_name_func  #533 (line in Coconut source)

            if _coconut_match_check_6:  #533 (line in Coconut source)

                    return lambda r: func(m(r))(r)  #533 (line in Coconut source)

        if not _coconut_match_check_6:  #534 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #534 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #534 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #534 (line in Coconut source)
            if TYPE_CHECKING:  #534 (line in Coconut source)
                m = _coconut_sentinel  #534 (line in Coconut source)
                func = _coconut_sentinel  #534 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("func" in _coconut_match_kwargs)):  #534 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("m")  #534 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("func")  #534 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_56, _Iterator):  #534 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_56  #534 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_57  #534 (line in Coconut source)
                    if not _coconut_match_kwargs:  #534 (line in Coconut source)
                        _coconut_match_check_6 = True  #534 (line in Coconut source)
            if _coconut_match_check_6:  #534 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #534 (line in Coconut source)
                    m = _coconut_match_set_name_m  #534 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #534 (line in Coconut source)
                    func = _coconut_match_set_name_func  #534 (line in Coconut source)

            if _coconut_match_check_6:  #534 (line in Coconut source)

                    return _coconut_tail_call(_flat_items, m, func)  #534 (line in Coconut source)

        if not _coconut_match_check_6:  #535 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #535 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #535 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #535 (line in Coconut source)
            if TYPE_CHECKING:  #535 (line in Coconut source)
                m = _coconut_sentinel  #535 (line in Coconut source)
                func = _coconut_sentinel  #535 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("func" in _coconut_match_kwargs)):  #535 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("m")  #535 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("func")  #535 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_58, _Iterable):  #535 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_58  #535 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_59  #535 (line in Coconut source)
                    if not _coconut_match_kwargs:  #535 (line in Coconut source)
                        _coconut_match_check_6 = True  #535 (line in Coconut source)
            if _coconut_match_check_6:  #535 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #535 (line in Coconut source)
                    m = _coconut_match_set_name_m  #535 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #535 (line in Coconut source)
                    func = _coconut_match_set_name_func  #535 (line in Coconut source)

            if _coconut_match_check_6:  #535 (line in Coconut source)

                    return _coconut_tail_call(rebuild, m, _flat_items(m, func))  #535 (line in Coconut source)

        if not _coconut_match_check_6:  #536 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #536 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #536 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #536 (line in Coconut source)
            if TYPE_CHECKING:  #536 (line in Coconut source)
                m = _coconut_sentinel  #536 (line in Coconut source)
                func = _coconut_sentinel  #536 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("func" in _coconut_match_kwargs)):  #536 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("m")  #536 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("func")  #536 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_60  #536 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_61  #536 (line in Coconut source)
                if not _coconut_match_kwargs:  #536 (line in Coconut source)
                    _coconut_match_check_6 = True  #536 (line in Coconut source)
            if _coconut_match_check_6:  #536 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #536 (line in Coconut source)
                    m = _coconut_match_set_name_m  #536 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #536 (line in Coconut source)
                    func = _coconut_match_set_name_func  #536 (line in Coconut source)

            if _coconut_match_check_6:  #536 (line in Coconut source)

                    return _coconut_tail_call(_no_instance, "Monad", m)  #536 (line in Coconut source)



        if _coconut_match_check_6 is False:  #516 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bind[A, B, R, F]:', _coconut_match_args)  #516 (line in Coconut source)




@_coconut_tco  #539 (line in Coconut source)
def bindFrom(func: T.Any, m: T.Any) -> T.Any:  #539 (line in Coconut source)
    """
    bindFrom :: Monad m => (a -> m b) -> m a -> m b
    bindFrom = (=<<)
    """  #543 (line in Coconut source)
    return _coconut_tail_call((bind), m, func)  #544 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindFrom)  #539 (line in Coconut source)


@_coconut_tco  #547 (line in Coconut source)
def seqM(m1: T.Any, m2: T.Any) -> T.Any:  #547 (line in Coconut source)
    """
    seqM :: Monad m => m a -> m b -> m b
    seqM = (>>)
    """  #551 (line in Coconut source)
    return _coconut_tail_call((bind), m1, (lambda _: m2))  #552 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seqM)  #547 (line in Coconut source)


@_coconut_tco  #555 (line in Coconut source)
def join(mm: T.Any) -> T.Any:  #555 (line in Coconut source)
    """
    join :: Monad m => m (m a) -> m a
    -- join is overridden by the __join__ method, if there is one,
    --  and is otherwise bind(mm, id)
    """  #560 (line in Coconut source)
    if (hasattr)(mm, "__join__") and not (hasattr)(mm, "__bind__"):  #561 (line in Coconut source)
        return _coconut_tail_call(mm.__join__)  #561 (line in Coconut source)
    return _coconut_tail_call((bind), mm, ident)  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(join)  #555 (line in Coconut source)


def kleisli(f: T.Any, g: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #564 (line in Coconut source)
    """
    kleisli :: Monad m => (a -> m b) -> (b -> m c) -> a -> m c
    kleisli = (>=>)
    """  #568 (line in Coconut source)
    return lambda *args, **kwargs: (bind)(f(*args, **kwargs), g)  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisli)  #564 (line in Coconut source)


@_coconut_tco  #572 (line in Coconut source)
def kleisliFrom(g: T.Any, f: T.Any) -> _coconut.typing.Callable[..., T.Any]:  #572 (line in Coconut source)
    """
    kleisliFrom :: Monad m => (b -> m c) -> (a -> m b) -> a -> m c
    kleisliFrom = (<=<)
    """  #576 (line in Coconut source)
    return _coconut_tail_call(kleisli, f, g)  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kleisliFrom)  #572 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #580 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #580 (line in Coconut source)

@_coconut_tco  #580 (line in Coconut source)
def liftM(func: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_B_5], m: T.Any) -> T.Any:  #580 (line in Coconut source)
    """
    liftM :: Monad m => (a1 -> r) -> m a1 -> m r
    """  #583 (line in Coconut source)
    return _coconut_tail_call((bind), m, (lambda x: pure(func(x))))  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM)  #580 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #587 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #587 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #587 (line in Coconut source)

@_coconut_tco  #587 (line in Coconut source)
def liftM2(func: _coconut.typing.Callable[[_coconut_typevar_A_7, _coconut_typevar_B_6], _coconut_typevar_C_2], m1: T.Any, m2: T.Any) -> T.Any:  #587 (line in Coconut source)
    """
    liftM2 :: Monad m => (a1 -> a2 -> r) -> m a1 -> m a2 -> m r
    """  #590 (line in Coconut source)
    return _coconut_tail_call((bind), m1, (lambda x: (bind)(m2, (lambda y: pure(func(x, y))))))  #591 (line in Coconut source)


# Semigroup and Monoid:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM2)  #587 (line in Coconut source)


if TYPE_CHECKING:  #597 (line in Coconut source)
    @_coconut_tco  #597 (line in Coconut source)
    def _mappend(x: T.Any, y: T.Any) -> T.Any:  #597 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #597 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #597 (line in Coconut source)
else:  #597 (line in Coconut source)
    @_coconut_tco  #597 (line in Coconut source)
    @_coconut_mark_as_match  #598 (line in Coconut source)
    def _mappend(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #597 (line in Coconut source)
        """mappend on two values of the same type (once placeholders are resolved)."""  #597 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #597 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #597 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #597 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #597 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #597 (line in Coconut source)
        if not _coconut_match_check_7:  #600 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #600 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #600 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #600 (line in Coconut source)
            if TYPE_CHECKING:  #600 (line in Coconut source)
                x = _coconut_sentinel  #600 (line in Coconut source)
                y = _coconut_sentinel  #600 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("y" in _coconut_match_kwargs)):  #600 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #600 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("y")  #600 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_62  #600 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_63  #600 (line in Coconut source)
                if not _coconut_match_kwargs:  #600 (line in Coconut source)
                    _coconut_match_check_7 = True  #600 (line in Coconut source)
            if _coconut_match_check_7:  #600 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #600 (line in Coconut source)
                    x = _coconut_match_set_name_x  #600 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #600 (line in Coconut source)
                    y = _coconut_match_set_name_y  #600 (line in Coconut source)
            if _coconut_match_check_7 and not ((hasattr)(x, "__mappend__")):  #600 (line in Coconut source)
                _coconut_match_check_7 = False  #600 (line in Coconut source)

            if _coconut_match_check_7:  #600 (line in Coconut source)

                    if TYPE_CHECKING:  #600 (line in Coconut source)
                        assert (hasattr)(x, "__mappend__")  #600 (line in Coconut source)
                    return _coconut_tail_call(x.__mappend__, y)  #600 (line in Coconut source)

        if not _coconut_match_check_7:  #601 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #601 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 2:  #601 (line in Coconut source)
                if _coconut_match_args[0] is None:  #601 (line in Coconut source)
                    if not _coconut_match_kwargs:  #601 (line in Coconut source)
                        _coconut_match_check_7 = True  #601 (line in Coconut source)

            if _coconut_match_check_7:  #601 (line in Coconut source)

                    return None  #601 (line in Coconut source)

        if not _coconut_match_check_7:  #602 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #602 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #602 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #602 (line in Coconut source)
            if TYPE_CHECKING:  #602 (line in Coconut source)
                x = _coconut_sentinel  #602 (line in Coconut source)
                y = _coconut_sentinel  #602 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("y" in _coconut_match_kwargs)):  #602 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #602 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("y")  #602 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_64):  #602 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_64  #602 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_65  #602 (line in Coconut source)
                    if not _coconut_match_kwargs:  #602 (line in Coconut source)
                        _coconut_match_check_7 = True  #602 (line in Coconut source)
            if _coconut_match_check_7:  #602 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #602 (line in Coconut source)
                    x = _coconut_match_set_name_x  #602 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #602 (line in Coconut source)
                    y = _coconut_match_set_name_y  #602 (line in Coconut source)
            if _coconut_match_check_7 and not (len(x) == len(y)):  #602 (line in Coconut source)
                _coconut_match_check_7 = False  #602 (line in Coconut source)

            if _coconut_match_check_7:  #602 (line in Coconut source)

                    if TYPE_CHECKING:  #602 (line in Coconut source)
                        assert len(x) == len(y)  #602 (line in Coconut source)
                    return tuple((mappend(a, b) for a, b in zip(x, y)))  #602 (line in Coconut source)

        if not _coconut_match_check_7:  #603 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #603 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 2:  #603 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_args[0]):  #603 (line in Coconut source)
                    if not _coconut_match_kwargs:  #603 (line in Coconut source)
                        _coconut_match_check_7 = True  #603 (line in Coconut source)

            if _coconut_match_check_7:  #603 (line in Coconut source)

                    raise TypeError("mappend: tuples must have the same length")  #604 (line in Coconut source)

        if not _coconut_match_check_7:  #605 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #605 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 2:  #605 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (bool, int, float, complex)):  #605 (line in Coconut source)
                    if not _coconut_match_kwargs:  #605 (line in Coconut source)
                        _coconut_match_check_7 = True  #605 (line in Coconut source)

            if _coconut_match_check_7:  #605 (line in Coconut source)

                    raise TypeError("numbers have multiple Semigroup instances; use Sum, Product, Min, Max, Any, or All from prelude.Data.Monoid")  #606 (line in Coconut source)

        if not _coconut_match_check_7:  #609 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #609 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #609 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #609 (line in Coconut source)
            if TYPE_CHECKING:  #609 (line in Coconut source)
                x = _coconut_sentinel  #609 (line in Coconut source)
                y = _coconut_sentinel  #609 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("y" in _coconut_match_kwargs)):  #609 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #609 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("y")  #609 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_66, (str, bytes, list)):  #609 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_66  #609 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_67  #609 (line in Coconut source)
                    if not _coconut_match_kwargs:  #609 (line in Coconut source)
                        _coconut_match_check_7 = True  #609 (line in Coconut source)
            if _coconut_match_check_7:  #609 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #609 (line in Coconut source)
                    x = _coconut_match_set_name_x  #609 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #609 (line in Coconut source)
                    y = _coconut_match_set_name_y  #609 (line in Coconut source)

            if _coconut_match_check_7:  #609 (line in Coconut source)

                    return x + y  #609 (line in Coconut source)

        if not _coconut_match_check_7:  #610 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #610 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #610 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #610 (line in Coconut source)
            if TYPE_CHECKING:  #610 (line in Coconut source)
                x = _coconut_sentinel  #610 (line in Coconut source)
                y = _coconut_sentinel  #610 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("y" in _coconut_match_kwargs)):  #610 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #610 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("y")  #610 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_68, (set, frozenset)):  #610 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_68  #610 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_69  #610 (line in Coconut source)
                    if not _coconut_match_kwargs:  #610 (line in Coconut source)
                        _coconut_match_check_7 = True  #610 (line in Coconut source)
            if _coconut_match_check_7:  #610 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #610 (line in Coconut source)
                    x = _coconut_match_set_name_x  #610 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #610 (line in Coconut source)
                    y = _coconut_match_set_name_y  #610 (line in Coconut source)

            if _coconut_match_check_7:  #610 (line in Coconut source)

                    return x | y  #610 (line in Coconut source)

        if not _coconut_match_check_7:  #611 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #611 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #611 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #611 (line in Coconut source)
            if TYPE_CHECKING:  #611 (line in Coconut source)
                x = _coconut_sentinel  #611 (line in Coconut source)
                y = _coconut_sentinel  #611 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("y" in _coconut_match_kwargs)):  #611 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #611 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("y")  #611 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_70, _Mapping):  #611 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_70  #611 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_71  #611 (line in Coconut source)
                    if not _coconut_match_kwargs:  #611 (line in Coconut source)
                        _coconut_match_check_7 = True  #611 (line in Coconut source)
            if _coconut_match_check_7:  #611 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #611 (line in Coconut source)
                    x = _coconut_match_set_name_x  #611 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #611 (line in Coconut source)
                    y = _coconut_match_set_name_y  #611 (line in Coconut source)

            if _coconut_match_check_7:  #611 (line in Coconut source)

                    return _coconut_tail_call(rebuild, x, (flatten)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: y.items(), lambda: x.items()))))  #611 (line in Coconut source)

        if not _coconut_match_check_7:  #612 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #612 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #612 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #612 (line in Coconut source)
            if TYPE_CHECKING:  #612 (line in Coconut source)
                f = _coconut_sentinel  #612 (line in Coconut source)
                g = _coconut_sentinel  #612 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("g" in _coconut_match_kwargs)):  #612 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("f")  #612 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("g")  #612 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_72):  #612 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_match_temp_72  #612 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_73  #612 (line in Coconut source)
                    if not _coconut_match_kwargs:  #612 (line in Coconut source)
                        _coconut_match_check_7 = True  #612 (line in Coconut source)
            if _coconut_match_check_7:  #612 (line in Coconut source)
                if _coconut_match_set_name_f is not _coconut_sentinel:  #612 (line in Coconut source)
                    f = _coconut_match_set_name_f  #612 (line in Coconut source)
                if _coconut_match_set_name_g is not _coconut_sentinel:  #612 (line in Coconut source)
                    g = _coconut_match_set_name_g  #612 (line in Coconut source)

            if _coconut_match_check_7:  #612 (line in Coconut source)

                    return lambda *args, **kwargs: mappend(f(*args, **kwargs), g(*args, **kwargs))  #612 (line in Coconut source)

        if not _coconut_match_check_7:  #613 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #613 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #613 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #613 (line in Coconut source)
            if TYPE_CHECKING:  #613 (line in Coconut source)
                x = _coconut_sentinel  #613 (line in Coconut source)
                y = _coconut_sentinel  #613 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("y" in _coconut_match_kwargs)):  #613 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #613 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("y")  #613 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_74, _Iterator):  #613 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_74  #613 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_75  #613 (line in Coconut source)
                    if not _coconut_match_kwargs:  #613 (line in Coconut source)
                        _coconut_match_check_7 = True  #613 (line in Coconut source)
            if _coconut_match_check_7:  #613 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #613 (line in Coconut source)
                    x = _coconut_match_set_name_x  #613 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #613 (line in Coconut source)
                    y = _coconut_match_set_name_y  #613 (line in Coconut source)

            if _coconut_match_check_7:  #613 (line in Coconut source)

                    return _coconut_tail_call(_coconut_flatten, _coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #613 (line in Coconut source)

        if not _coconut_match_check_7:  #614 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #614 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #614 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #614 (line in Coconut source)
            if TYPE_CHECKING:  #614 (line in Coconut source)
                x = _coconut_sentinel  #614 (line in Coconut source)
                y = _coconut_sentinel  #614 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("y" in _coconut_match_kwargs)):  #614 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #614 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("y")  #614 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_76, _Iterable):  #614 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_76  #614 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_77  #614 (line in Coconut source)
                    if not _coconut_match_kwargs:  #614 (line in Coconut source)
                        _coconut_match_check_7 = True  #614 (line in Coconut source)
            if _coconut_match_check_7:  #614 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #614 (line in Coconut source)
                    x = _coconut_match_set_name_x  #614 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #614 (line in Coconut source)
                    y = _coconut_match_set_name_y  #614 (line in Coconut source)

            if _coconut_match_check_7:  #614 (line in Coconut source)

                    return _coconut_tail_call(rebuild, x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #614 (line in Coconut source)

        if not _coconut_match_check_7:  #615 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #615 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #615 (line in Coconut source)
            if TYPE_CHECKING:  #615 (line in Coconut source)
                x = _coconut_sentinel  #615 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) == 2) and ("x" not in _coconut_match_kwargs):  #615 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #615 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_78  #615 (line in Coconut source)
                if not _coconut_match_kwargs:  #615 (line in Coconut source)
                    _coconut_match_check_7 = True  #615 (line in Coconut source)
            if _coconut_match_check_7:  #615 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #615 (line in Coconut source)
                    x = _coconut_match_set_name_x  #615 (line in Coconut source)

            if _coconut_match_check_7:  #615 (line in Coconut source)

                    return _coconut_tail_call(_no_instance, "Semigroup", x)  #615 (line in Coconut source)



        if _coconut_match_check_7 is False:  #597 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mappend:', _coconut_match_args)  #597 (line in Coconut source)




if TYPE_CHECKING:  #618 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #618 (line in Coconut source)
    @_coconut_tco  #618 (line in Coconut source)
    def mappend(x: _coconut_typevar_A_8, y: _coconut_typevar_A_8) -> _coconut_typevar_A_8:  #618 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #618 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #618 (line in Coconut source)
else:  #618 (line in Coconut source)
    @_coconut_tco  #618 (line in Coconut source)
    @_coconut_mark_as_match  #626 (line in Coconut source)
    def mappend(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #618 (line in Coconut source)
        """
    mappend :: Semigroup a => a -> a -> a
    mappend = (<>)
    -- mappend is overridden by the __mappend__ method (and mempty by the
    --  __mempty__ method); the default instances are concatenation for
    --  sequences, union for sets, left-biased union for mappings,
    --  componentwise for tuples, and pointwise for functions
    """  #618 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #618 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #618 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #618 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #618 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #618 (line in Coconut source)
        if not _coconut_match_check_8:  #628 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #628 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #628 (line in Coconut source)
            if TYPE_CHECKING:  #628 (line in Coconut source)
                y = _coconut_sentinel  #628 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 1) != ("y" in _coconut_match_kwargs)):  #628 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0]  #628 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("y")  #628 (line in Coconut source)
                _coconut_match_temp_81 = Mempty  #628 (line in Coconut source)
                _coconut_match_temp_82 = _coconut.getattr(_coconut_match_temp_81, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_81, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_81)  #628 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_80  #628 (line in Coconut source)
                if not _coconut_match_kwargs:  #628 (line in Coconut source)
                    _coconut_match_check_8 = True  #628 (line in Coconut source)
            if _coconut_match_check_8:  #628 (line in Coconut source)
                _coconut_match_check_8 = False  #628 (line in Coconut source)
                if not _coconut_match_check_8:  #628 (line in Coconut source)
                    if (_coconut_match_temp_82) and (_coconut.isinstance(_coconut_match_temp_79, Mempty)):  #628 (line in Coconut source)
                        _coconut_match_temp_83 = (_coconut_tuple_len(_coconut_match_temp_79) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_79, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_79) <= _coconut.len(_coconut.getattr(_coconut_match_temp_79, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_79, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_79, i) == _coconut.getattr(_coconut_match_temp_79, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_79, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_79, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_79) == 0  #628 (line in Coconut source)
                        if _coconut_match_temp_83:  #628 (line in Coconut source)
                            _coconut_match_check_8 = True  #628 (line in Coconut source)

                if not _coconut_match_check_8 and not TYPE_CHECKING:  #628 (line in Coconut source)
                    if (not _coconut_match_temp_82) and (_coconut.isinstance(_coconut_match_temp_79, Mempty)):  #628 (line in Coconut source)
                        _coconut_match_temp_84 = _coconut_self_match(Mempty, _coconut_match_temp_79)  # type: _coconut.bool  #628 (line in Coconut source)
                        _coconut_match_check_8 = True  #628 (line in Coconut source)
                    if _coconut_match_check_8:  #628 (line in Coconut source)
                        _coconut_match_check_8 = False  #628 (line in Coconut source)
                        if not _coconut_match_check_8 and not TYPE_CHECKING:  #628 (line in Coconut source)
                            if _coconut_match_temp_84:  #628 (line in Coconut source)
                                _coconut_match_check_8 = True  #628 (line in Coconut source)

                        if not _coconut_match_check_8:  #628 (line in Coconut source)
                            if not _coconut_match_temp_84:  #628 (line in Coconut source)
                                _coconut_match_temp_85 = _coconut.getattr(Mempty, '__match_args__', ())  # type: _coconut.typing.Any  #628 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_85, _coconut.tuple):  #628 (line in Coconut source)
                                    raise _coconut.TypeError("Mempty.__match_args__ must be a tuple")  #628 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_85) < 0:  #628 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'Mempty' only supports %s)" % (_coconut.len(_coconut_match_temp_85),))  #628 (line in Coconut source)
                                _coconut_match_check_8 = True  #628 (line in Coconut source)




            if _coconut_match_check_8:  #628 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #628 (line in Coconut source)
                    y = _coconut_match_set_name_y  #628 (line in Coconut source)

            if _coconut_match_check_8:  #628 (line in Coconut source)

                    return y  #628 (line in Coconut source)

        if not _coconut_match_check_8:  #629 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #629 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #629 (line in Coconut source)
            if TYPE_CHECKING:  #629 (line in Coconut source)
                x = _coconut_sentinel  #629 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) == 2) and ("x" not in _coconut_match_kwargs):  #629 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #629 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[1]  #629 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_86  #629 (line in Coconut source)
                _coconut_match_temp_88 = Mempty  #629 (line in Coconut source)
                _coconut_match_temp_89 = _coconut.getattr(_coconut_match_temp_88, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_88, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_88)  #629 (line in Coconut source)
                if not _coconut_match_kwargs:  #629 (line in Coconut source)
                    _coconut_match_check_8 = True  #629 (line in Coconut source)
            if _coconut_match_check_8:  #629 (line in Coconut source)
                _coconut_match_check_8 = False  #629 (line in Coconut source)
                if not _coconut_match_check_8:  #629 (line in Coconut source)
                    if (_coconut_match_temp_89) and (_coconut.isinstance(_coconut_match_temp_87, Mempty)):  #629 (line in Coconut source)
                        _coconut_match_temp_90 = (_coconut_tuple_len(_coconut_match_temp_87) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_87, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_87) <= _coconut.len(_coconut.getattr(_coconut_match_temp_87, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_87, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_87, i) == _coconut.getattr(_coconut_match_temp_87, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_87, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_87, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_87) == 0  #629 (line in Coconut source)
                        if _coconut_match_temp_90:  #629 (line in Coconut source)
                            _coconut_match_check_8 = True  #629 (line in Coconut source)

                if not _coconut_match_check_8 and not TYPE_CHECKING:  #629 (line in Coconut source)
                    if (not _coconut_match_temp_89) and (_coconut.isinstance(_coconut_match_temp_87, Mempty)):  #629 (line in Coconut source)
                        _coconut_match_temp_91 = _coconut_self_match(Mempty, _coconut_match_temp_87)  # type: _coconut.bool  #629 (line in Coconut source)
                        _coconut_match_check_8 = True  #629 (line in Coconut source)
                    if _coconut_match_check_8:  #629 (line in Coconut source)
                        _coconut_match_check_8 = False  #629 (line in Coconut source)
                        if not _coconut_match_check_8 and not TYPE_CHECKING:  #629 (line in Coconut source)
                            if _coconut_match_temp_91:  #629 (line in Coconut source)
                                _coconut_match_check_8 = True  #629 (line in Coconut source)

                        if not _coconut_match_check_8:  #629 (line in Coconut source)
                            if not _coconut_match_temp_91:  #629 (line in Coconut source)
                                _coconut_match_temp_92 = _coconut.getattr(Mempty, '__match_args__', ())  # type: _coconut.typing.Any  #629 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_92, _coconut.tuple):  #629 (line in Coconut source)
                                    raise _coconut.TypeError("Mempty.__match_args__ must be a tuple")  #629 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_92) < 0:  #629 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'Mempty' only supports %s)" % (_coconut.len(_coconut_match_temp_92),))  #629 (line in Coconut source)
                                _coconut_match_check_8 = True  #629 (line in Coconut source)




            if _coconut_match_check_8:  #629 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #629 (line in Coconut source)
                    x = _coconut_match_set_name_x  #629 (line in Coconut source)

            if _coconut_match_check_8:  #629 (line in Coconut source)

                    return x  #629 (line in Coconut source)

        if not _coconut_match_check_8:  #630 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #630 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #630 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #630 (line in Coconut source)
            if TYPE_CHECKING:  #630 (line in Coconut source)
                x = _coconut_sentinel  #630 (line in Coconut source)
                y = _coconut_sentinel  #630 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("y" in _coconut_match_kwargs)):  #630 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #630 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("y")  #630 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_93  #630 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_94  #630 (line in Coconut source)
                if not _coconut_match_kwargs:  #630 (line in Coconut source)
                    _coconut_match_check_8 = True  #630 (line in Coconut source)
            if _coconut_match_check_8:  #630 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #630 (line in Coconut source)
                    x = _coconut_match_set_name_x  #630 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #630 (line in Coconut source)
                    y = _coconut_match_set_name_y  #630 (line in Coconut source)

            if _coconut_match_check_8:  #630 (line in Coconut source)

                    return _coconut_tail_call((lambda rx: _mappend(rx, (asTypeOf)(y, rx))), ((asTypeOf)(x, y)))  #630 (line in Coconut source)



        if _coconut_match_check_8 is False:  #618 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mappend[A]:', _coconut_match_args)  #618 (line in Coconut source)




_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #633 (line in Coconut source)

@_coconut_tco  #633 (line in Coconut source)
def mconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_9]) -> _coconut_typevar_A_9:  #633 (line in Coconut source)
    """
    mconcat :: Monoid a => [a] -> a
    """  #636 (line in Coconut source)
    return _coconut_tail_call((_coconut_complex_partial(reduce, {0: lambda acc, x: mappend(x, acc), 2: mempty}, 3, ())), reversed(tuple(xs)))  #637 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mconcat)  #633 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #640 (line in Coconut source)

def sconcat(xs: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> _coconut_typevar_A_10:  #640 (line in Coconut source)
    """
    sconcat :: Semigroup a => NonEmpty a -> a
    """  #643 (line in Coconut source)
    return reduce(mappend, xs)  #644 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sconcat)  #640 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #647 (line in Coconut source)

@_coconut_tco  #647 (line in Coconut source)
def stimes(n: int, x: _coconut_typevar_A_11) -> _coconut_typevar_A_11:  #647 (line in Coconut source)
    """
    stimes :: (Integral b, Semigroup a) => b -> a -> a
    """  #650 (line in Coconut source)
    if n <= 0:  #651 (line in Coconut source)
        raise ValueError("stimes: positive multiplier expected")  #652 (line in Coconut source)
    return _coconut_tail_call((sconcat), (x,) * n)  #653 (line in Coconut source)


# Alternative and MonadPlus:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stimes)  #647 (line in Coconut source)


if TYPE_CHECKING:  #659 (line in Coconut source)
    @_coconut_tco  #659 (line in Coconut source)
    def _alt(x: T.Any, y: T.Any) -> T.Any:  #659 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #659 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #659 (line in Coconut source)
else:  #659 (line in Coconut source)
    @_coconut_tco  #659 (line in Coconut source)
    @_coconut_mark_as_match  #660 (line in Coconut source)
    def _alt(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #659 (line in Coconut source)
        """alt on two values of the same type (once placeholders are resolved)."""  #659 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #659 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #659 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #659 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #659 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #659 (line in Coconut source)
        if not _coconut_match_check_9:  #662 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #662 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #662 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #662 (line in Coconut source)
            if TYPE_CHECKING:  #662 (line in Coconut source)
                x = _coconut_sentinel  #662 (line in Coconut source)
                y = _coconut_sentinel  #662 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("y" in _coconut_match_kwargs)):  #662 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #662 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("y")  #662 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_95  #662 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_96  #662 (line in Coconut source)
                if not _coconut_match_kwargs:  #662 (line in Coconut source)
                    _coconut_match_check_9 = True  #662 (line in Coconut source)
            if _coconut_match_check_9:  #662 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #662 (line in Coconut source)
                    x = _coconut_match_set_name_x  #662 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #662 (line in Coconut source)
                    y = _coconut_match_set_name_y  #662 (line in Coconut source)
            if _coconut_match_check_9 and not ((hasattr)(x, "__alt__")):  #662 (line in Coconut source)
                _coconut_match_check_9 = False  #662 (line in Coconut source)

            if _coconut_match_check_9:  #662 (line in Coconut source)

                    if TYPE_CHECKING:  #662 (line in Coconut source)
                        assert (hasattr)(x, "__alt__")  #662 (line in Coconut source)
                    return _coconut_tail_call(x.__alt__, y)  #662 (line in Coconut source)

        if not _coconut_match_check_9:  #663 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #663 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #663 (line in Coconut source)
            if TYPE_CHECKING:  #663 (line in Coconut source)
                y = _coconut_sentinel  #663 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 1) != ("y" in _coconut_match_kwargs)):  #663 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], (Fail, Empty)):  #663 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("y")  #663 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_97  #663 (line in Coconut source)
                    if not _coconut_match_kwargs:  #663 (line in Coconut source)
                        _coconut_match_check_9 = True  #663 (line in Coconut source)
            if _coconut_match_check_9:  #663 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #663 (line in Coconut source)
                    y = _coconut_match_set_name_y  #663 (line in Coconut source)

            if _coconut_match_check_9:  #663 (line in Coconut source)

                    return y  #663 (line in Coconut source)

        if not _coconut_match_check_9:  #664 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #664 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #664 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #664 (line in Coconut source)
            if TYPE_CHECKING:  #664 (line in Coconut source)
                x = _coconut_sentinel  #664 (line in Coconut source)
                y = _coconut_sentinel  #664 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("y" in _coconut_match_kwargs)):  #664 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #664 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("y")  #664 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_98, (str, bytes, list, tuple)):  #664 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_98  #664 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_99  #664 (line in Coconut source)
                    if not _coconut_match_kwargs:  #664 (line in Coconut source)
                        _coconut_match_check_9 = True  #664 (line in Coconut source)
            if _coconut_match_check_9:  #664 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #664 (line in Coconut source)
                    x = _coconut_match_set_name_x  #664 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #664 (line in Coconut source)
                    y = _coconut_match_set_name_y  #664 (line in Coconut source)

            if _coconut_match_check_9:  #664 (line in Coconut source)

                    return x + y  #664 (line in Coconut source)

        if not _coconut_match_check_9:  #665 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #665 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #665 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #665 (line in Coconut source)
            if TYPE_CHECKING:  #665 (line in Coconut source)
                x = _coconut_sentinel  #665 (line in Coconut source)
                y = _coconut_sentinel  #665 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("y" in _coconut_match_kwargs)):  #665 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #665 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("y")  #665 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_100, _Iterator):  #665 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_100  #665 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_101  #665 (line in Coconut source)
                    if not _coconut_match_kwargs:  #665 (line in Coconut source)
                        _coconut_match_check_9 = True  #665 (line in Coconut source)
            if _coconut_match_check_9:  #665 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #665 (line in Coconut source)
                    x = _coconut_match_set_name_x  #665 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #665 (line in Coconut source)
                    y = _coconut_match_set_name_y  #665 (line in Coconut source)

            if _coconut_match_check_9:  #665 (line in Coconut source)

                    return _coconut_tail_call(_coconut_flatten, _coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y))))  #665 (line in Coconut source)

        if not _coconut_match_check_9:  #666 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #666 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #666 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #666 (line in Coconut source)
            if TYPE_CHECKING:  #666 (line in Coconut source)
                x = _coconut_sentinel  #666 (line in Coconut source)
                y = _coconut_sentinel  #666 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("y" in _coconut_match_kwargs)):  #666 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #666 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("y")  #666 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_102, _Iterable):  #666 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_102  #666 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_103  #666 (line in Coconut source)
                    if not _coconut_match_kwargs:  #666 (line in Coconut source)
                        _coconut_match_check_9 = True  #666 (line in Coconut source)
            if _coconut_match_check_9:  #666 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #666 (line in Coconut source)
                    x = _coconut_match_set_name_x  #666 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #666 (line in Coconut source)
                    y = _coconut_match_set_name_y  #666 (line in Coconut source)

            if _coconut_match_check_9:  #666 (line in Coconut source)

                    return _coconut_tail_call(rebuild, x, _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: x), _coconut_eager_thunk(lambda: y)))))  #666 (line in Coconut source)

        if not _coconut_match_check_9:  #667 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #667 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #667 (line in Coconut source)
            if TYPE_CHECKING:  #667 (line in Coconut source)
                x = _coconut_sentinel  #667 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) == 2) and ("x" not in _coconut_match_kwargs):  #667 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #667 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_104  #667 (line in Coconut source)
                if not _coconut_match_kwargs:  #667 (line in Coconut source)
                    _coconut_match_check_9 = True  #667 (line in Coconut source)
            if _coconut_match_check_9:  #667 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #667 (line in Coconut source)
                    x = _coconut_match_set_name_x  #667 (line in Coconut source)

            if _coconut_match_check_9:  #667 (line in Coconut source)

                    return _coconut_tail_call(_no_instance, "Alternative", x)  #667 (line in Coconut source)



        if _coconut_match_check_9 is False:  #659 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _alt:', _coconut_match_args)  #659 (line in Coconut source)




if TYPE_CHECKING:  #670 (line in Coconut source)
    @_coconut_tco  #670 (line in Coconut source)
    def alt(x: T.Any, y: T.Any) -> T.Any:  #670 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #670 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #670 (line in Coconut source)
else:  #670 (line in Coconut source)
    @_coconut_tco  #670 (line in Coconut source)
    @_coconut_mark_as_match  #676 (line in Coconut source)
    def alt(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #670 (line in Coconut source)
        """
    alt :: Alternative f => f a -> f a -> f a
    alt = (<|>)
    -- alt is overridden by the __alt__ method (and empty by the
    --  __empty__ method); the default instance is concatenation
    """  #670 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #670 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #670 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #670 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #670 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #670 (line in Coconut source)
        if not _coconut_match_check_10:  #678 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #678 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #678 (line in Coconut source)
            if TYPE_CHECKING:  #678 (line in Coconut source)
                y = _coconut_sentinel  #678 (line in Coconut source)
            if (1 <= _coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 1) != ("y" in _coconut_match_kwargs)):  #678 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[0]  #678 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("y")  #678 (line in Coconut source)
                _coconut_match_temp_107 = Empty  #678 (line in Coconut source)
                _coconut_match_temp_108 = _coconut.getattr(_coconut_match_temp_107, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_107, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_107)  #678 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_106  #678 (line in Coconut source)
                if not _coconut_match_kwargs:  #678 (line in Coconut source)
                    _coconut_match_check_10 = True  #678 (line in Coconut source)
            if _coconut_match_check_10:  #678 (line in Coconut source)
                _coconut_match_check_10 = False  #678 (line in Coconut source)
                if not _coconut_match_check_10:  #678 (line in Coconut source)
                    if (_coconut_match_temp_108) and (_coconut.isinstance(_coconut_match_temp_105, Empty)):  #678 (line in Coconut source)
                        _coconut_match_temp_109 = (_coconut_tuple_len(_coconut_match_temp_105) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_105, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_105) <= _coconut.len(_coconut.getattr(_coconut_match_temp_105, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_105, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_105, i) == _coconut.getattr(_coconut_match_temp_105, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_105, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_105, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_105) == 0  #678 (line in Coconut source)
                        if _coconut_match_temp_109:  #678 (line in Coconut source)
                            _coconut_match_check_10 = True  #678 (line in Coconut source)

                if not _coconut_match_check_10 and not TYPE_CHECKING:  #678 (line in Coconut source)
                    if (not _coconut_match_temp_108) and (_coconut.isinstance(_coconut_match_temp_105, Empty)):  #678 (line in Coconut source)
                        _coconut_match_temp_110 = _coconut_self_match(Empty, _coconut_match_temp_105)  # type: _coconut.bool  #678 (line in Coconut source)
                        _coconut_match_check_10 = True  #678 (line in Coconut source)
                    if _coconut_match_check_10:  #678 (line in Coconut source)
                        _coconut_match_check_10 = False  #678 (line in Coconut source)
                        if not _coconut_match_check_10 and not TYPE_CHECKING:  #678 (line in Coconut source)
                            if _coconut_match_temp_110:  #678 (line in Coconut source)
                                _coconut_match_check_10 = True  #678 (line in Coconut source)

                        if not _coconut_match_check_10:  #678 (line in Coconut source)
                            if not _coconut_match_temp_110:  #678 (line in Coconut source)
                                _coconut_match_temp_111 = _coconut.getattr(Empty, '__match_args__', ())  # type: _coconut.typing.Any  #678 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_111, _coconut.tuple):  #678 (line in Coconut source)
                                    raise _coconut.TypeError("Empty.__match_args__ must be a tuple")  #678 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_111) < 0:  #678 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'Empty' only supports %s)" % (_coconut.len(_coconut_match_temp_111),))  #678 (line in Coconut source)
                                _coconut_match_check_10 = True  #678 (line in Coconut source)




            if _coconut_match_check_10:  #678 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #678 (line in Coconut source)
                    y = _coconut_match_set_name_y  #678 (line in Coconut source)

            if _coconut_match_check_10:  #678 (line in Coconut source)

                    return y  #678 (line in Coconut source)

        if not _coconut_match_check_10:  #679 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #679 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #679 (line in Coconut source)
            if TYPE_CHECKING:  #679 (line in Coconut source)
                x = _coconut_sentinel  #679 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) == 2) and ("x" not in _coconut_match_kwargs):  #679 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #679 (line in Coconut source)
                _coconut_match_temp_113 = _coconut_match_args[1]  #679 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_112  #679 (line in Coconut source)
                _coconut_match_temp_114 = Empty  #679 (line in Coconut source)
                _coconut_match_temp_115 = _coconut.getattr(_coconut_match_temp_114, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_114, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_114)  #679 (line in Coconut source)
                if not _coconut_match_kwargs:  #679 (line in Coconut source)
                    _coconut_match_check_10 = True  #679 (line in Coconut source)
            if _coconut_match_check_10:  #679 (line in Coconut source)
                _coconut_match_check_10 = False  #679 (line in Coconut source)
                if not _coconut_match_check_10:  #679 (line in Coconut source)
                    if (_coconut_match_temp_115) and (_coconut.isinstance(_coconut_match_temp_113, Empty)):  #679 (line in Coconut source)
                        _coconut_match_temp_116 = (_coconut_tuple_len(_coconut_match_temp_113) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_113, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_113) <= _coconut.len(_coconut.getattr(_coconut_match_temp_113, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_113, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_113, i) == _coconut.getattr(_coconut_match_temp_113, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_113, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_113, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_113) == 0  #679 (line in Coconut source)
                        if _coconut_match_temp_116:  #679 (line in Coconut source)
                            _coconut_match_check_10 = True  #679 (line in Coconut source)

                if not _coconut_match_check_10 and not TYPE_CHECKING:  #679 (line in Coconut source)
                    if (not _coconut_match_temp_115) and (_coconut.isinstance(_coconut_match_temp_113, Empty)):  #679 (line in Coconut source)
                        _coconut_match_temp_117 = _coconut_self_match(Empty, _coconut_match_temp_113)  # type: _coconut.bool  #679 (line in Coconut source)
                        _coconut_match_check_10 = True  #679 (line in Coconut source)
                    if _coconut_match_check_10:  #679 (line in Coconut source)
                        _coconut_match_check_10 = False  #679 (line in Coconut source)
                        if not _coconut_match_check_10 and not TYPE_CHECKING:  #679 (line in Coconut source)
                            if _coconut_match_temp_117:  #679 (line in Coconut source)
                                _coconut_match_check_10 = True  #679 (line in Coconut source)

                        if not _coconut_match_check_10:  #679 (line in Coconut source)
                            if not _coconut_match_temp_117:  #679 (line in Coconut source)
                                _coconut_match_temp_118 = _coconut.getattr(Empty, '__match_args__', ())  # type: _coconut.typing.Any  #679 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_118, _coconut.tuple):  #679 (line in Coconut source)
                                    raise _coconut.TypeError("Empty.__match_args__ must be a tuple")  #679 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_118) < 0:  #679 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'Empty' only supports %s)" % (_coconut.len(_coconut_match_temp_118),))  #679 (line in Coconut source)
                                _coconut_match_check_10 = True  #679 (line in Coconut source)




            if _coconut_match_check_10:  #679 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #679 (line in Coconut source)
                    x = _coconut_match_set_name_x  #679 (line in Coconut source)

            if _coconut_match_check_10:  #679 (line in Coconut source)

                    return x  #679 (line in Coconut source)

        if not _coconut_match_check_10:  #680 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #680 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #680 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #680 (line in Coconut source)
            if TYPE_CHECKING:  #680 (line in Coconut source)
                x = _coconut_sentinel  #680 (line in Coconut source)
                y = _coconut_sentinel  #680 (line in Coconut source)
            if (_coconut.len(_coconut_match_args) <= 2) and ((_coconut.len(_coconut_match_args) > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut.len(_coconut_match_args) > 1) != ("y" in _coconut_match_kwargs)):  #680 (line in Coconut source)
                _coconut_match_temp_119 = _coconut_match_args[0] if _coconut.len(_coconut_match_args) > 0 else _coconut_match_kwargs.pop("x")  #680 (line in Coconut source)
                _coconut_match_temp_120 = _coconut_match_args[1] if _coconut.len(_coconut_match_args) > 1 else _coconut_match_kwargs.pop("y")  #680 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_119  #680 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_120  #680 (line in Coconut source)
                if not _coconut_match_kwargs:  #680 (line in Coconut source)
                    _coconut_match_check_10 = True  #680 (line in Coconut source)
            if _coconut_match_check_10:  #680 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #680 (line in Coconut source)
                    x = _coconut_match_set_name_x  #680 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #680 (line in Coconut source)
                    y = _coconut_match_set_name_y  #680 (line in Coconut source)

            if _coconut_match_check_10:  #680 (line in Coconut source)

                    return _coconut_tail_call((lambda rx: _alt(rx, (asTypeOf)(y, rx))), ((asTypeOf)(x, y)))  #680 (line in Coconut source)



        if _coconut_match_check_10 is False:  #670 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def alt:', _coconut_match_args)  #670 (line in Coconut source)




mplus = alt  #683 (line in Coconut source)

#: mzero :: MonadPlus m => m a
mzero: T.Any = empty  #686 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #686 (line in Coconut source)


@_coconut_tco  #689 (line in Coconut source)
def guard(cond: bool) -> T.Any:  #689 (line in Coconut source)
    """
    guard :: Alternative f => Bool -> f ()
    """  #692 (line in Coconut source)
    if cond:  #693 (line in Coconut source)
        return _coconut_tail_call(pure, ())  #693 (line in Coconut source)
    return empty  #693 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(guard)  #689 (line in Coconut source)


@_coconut_tco  #696 (line in Coconut source)
def optional(xs: T.Any) -> T.Any:  #696 (line in Coconut source)
    """
    import Control.Applicative
    optional :: Alternative f => f a -> f (Maybe a)
    """  #700 (line in Coconut source)
    from prelude.base.types import Just  #701 (line in Coconut source)
    from prelude.base.types import nothing  #701 (line in Coconut source)
    return _coconut_tail_call((alt), fmap(Just, xs), pure(nothing))  #702 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #696 (line in Coconut source)


__all__ = ["bot", "Polymorphic", "Pure", "Fail", "Mempty", "Empty", "Deferred", "Lift", "LiftIO", "lift", "liftIO", "rebuild", "pure_as", "fail_as", "mempty_as", "empty_as", "mempty", "empty", "pure", "return_", "fail", "asTypeOf", "SupportsFmap", "fmap", "fmapConst", "fmapFlipped", "fmapConstFlipped", "void", "ap", "liftA", "liftA2", "liftA3", "seqAr", "seqAl", "apFlipped", "SupportsBind", "bind", "bindFrom", "seqM", "join", "kleisli", "kleisliFrom", "liftM", "liftM2", "mappend", "mconcat", "sconcat", "stimes", "alt", "mplus", "mzero", "guard", "optional"]  #705 (line in Coconut source)
