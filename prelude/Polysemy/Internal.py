#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x18baa04d

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Polysemy/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Polysemy.Internal: the Sem monad, which is a program of operations, and the
functions that interpreters are made from.

An interpreter goes through a program one operation at a time, handling its own
effect's, and passing the others on. An operation that has actions inside it is
passed on together with a way to run them with the interpreter's state (a
Weaving), so that, for example, runState's state is kept or lost inside a catch
depending on which of runState and runError is run first.

Haskell finds an operation's interpreter by its type, in a list of effects.
Here it's the first one that's for the operation's effect, or the one after
that for each time that the operation was raised (see raise_).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.base.classes import Monadic  #18 (line in Coconut source)
from prelude.base.classes import asActionOf  #18 (line in Coconut source)
from prelude.base.classes import bind  #18 (line in Coconut source)
from prelude.base.classes import fmap  #18 (line in Coconut source)
from prelude.base.classes import liftA2  #18 (line in Coconut source)
from prelude.base.classes import mappend  #18 (line in Coconut source)
from prelude.base.classes import mempty  #18 (line in Coconut source)
from prelude.base.classes import pure  #18 (line in Coconut source)
from prelude.base.types import Just  #28 (line in Coconut source)
from prelude.base.types import Maybe  #28 (line in Coconut source)
from prelude.base.types import error  #28 (line in Coconut source)
from prelude.util import type_parts  #29 (line in Coconut source)

#: which effect an operation is of: a class, or a tuple with a label and a class
if TYPE_CHECKING:  #32 (line in Coconut source)
    Key = _coconut.TypeAliasType("Key", 'T.Any')  # type: _coconut.typing.TypeAlias  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    Key = _coconut_type_alias('Key', 'T.Any', _coconut.globals())  #32 (line in Coconut source)

if TYPE_CHECKING:  #33 (line in Coconut source)
    _Frames = _coconut.TypeAliasType("_Frames", 'T.Any')  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _Frames = _coconut_type_alias('_Frames', 'T.Any', _coconut.globals())  #33 (line in Coconut source)

if TYPE_CHECKING:  #34 (line in Coconut source)
    _Action = _coconut.TypeAliasType("_Action", 'T.Any')  # type: _coconut.typing.TypeAlias  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    _Action = _coconut_type_alias('_Action', 'T.Any', _coconut.globals())  #34 (line in Coconut source)

if TYPE_CHECKING:  #35 (line in Coconut source)
    _Interpreter = _coconut.TypeAliasType("_Interpreter", '_coconut.typing.Callable[[_Action], Sem[T.Any]]')  # type: _coconut.typing.TypeAlias  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    _Interpreter = _coconut_type_alias('_Interpreter', '_coconut.typing.Callable[[_Action], Sem[T.Any]]', _coconut.globals())  #35 (line in Coconut source)



# Functors, for an interpreter's state:


class _Identity(_coconut.NamedTuple("_Identity", [("value", 'T.Any')])):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('value',)  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        value: T.Any  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _Identity:  #42 (line in Coconut source)
        return _Identity(func(self.value))  #42 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #42 (line in Coconut source)

class _Compose(_coconut.NamedTuple("_Compose", [("value", 'T.Any')])):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('value',)  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        value: T.Any  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _Compose:  #46 (line in Coconut source)
        return _Compose(fmap(lambda x: fmap(func, x), self.value))  #47 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #47 (line in Coconut source)

class _With(_coconut.NamedTuple("_With", [("state", 'T.Any'), ("value", 'T.Any')])):  #50 (line in Coconut source)
    """((,) s), which isn't what fmap takes a tuple for here."""  #51 (line in Coconut source)

    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('state', 'value')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        state: T.Any  #50 (line in Coconut source)
        value: T.Any  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (state, value,) = _coconut.data_field_getters(2)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> _With:  #53 (line in Coconut source)
        return _With(  #53 (line in Coconut source)
            self.state, func(self.value))  #54 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('state', 'value'))  #53 (line in Coconut source)

@_coconut_tco  #58 (line in Coconut source)
def fill(state: T.Any, x: T.Any) -> T.Any:  #58 (line in Coconut source)
    """
    (<$) :: Functor f => a -> f b -> f a, with its arguments the other way around
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(const(x), state)  #62 (line in Coconut source)


# Operations on their way to an interpreter:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fill)  #58 (line in Coconut source)


class Weaving(_coconut.NamedTuple("Weaving", [("weaveEffect", 'T.Any'), ("weaveState", 'T.Any'), ("weaveDistrib", '_coconut.typing.Callable[[T.Any], Sem[T.Any]]'), ("weaveResult", '_coconut.typing.Callable[[T.Any], T.Any]'), ("weaveInspect", '_coconut.typing.Callable[[T.Any], Maybe[T.Any]]')])):  #68 (line in Coconut source)
    """
    data Weaving e mAfter resultType where
      Weaving :: Functor f => {
          weaveEffect  :: e (Sem rInitial) a
        , weaveState   :: f ()
        , weaveDistrib :: forall x. f (Sem rInitial x) -> mAfter (f x)
        , weaveResult  :: f a -> resultType
        , weaveInspect :: forall x. f x -> Maybe x
      } -> Weaving e mAfter resultType
    -- an operation, with the state of the interpreters it has gone through:
    --  weaveDistrib runs an action from inside it with that state
    """  #86 (line in Coconut source)

    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('weaveEffect', 'weaveState', 'weaveDistrib', 'weaveResult', 'weaveInspect')  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        weaveEffect: T.Any  #68 (line in Coconut source)
        weaveState: T.Any  #68 (line in Coconut source)
        weaveDistrib: _coconut.typing.Callable[[T.Any], Sem[T.Any]]  #68 (line in Coconut source)
        weaveResult: _coconut.typing.Callable[[T.Any], T.Any]  #68 (line in Coconut source)
        weaveInspect: _coconut.typing.Callable[[T.Any], Maybe[T.Any]]  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (weaveEffect, weaveState, weaveDistrib, weaveResult, weaveInspect,) = _coconut.data_field_getters(5)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)

    @_coconut_tco  #88 (line in Coconut source)
    def hoist(self, func: _Interpreter) -> Weaving:  #88 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(weaveDistrib=_coconut_base_compose(self.weaveDistrib, (func, 0, False)))  #89 (line in Coconut source)


    @_coconut_tco  #91 (line in Coconut source)
    def finish(self, x: T.Any) -> T.Any:  #91 (line in Coconut source)
        """The result, if the operation doesn't change the state."""  #92 (line in Coconut source)
        return _coconut_tail_call_of(self.weaveResult)(fill(self.weaveState, x))  #93 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('weaveEffect', 'weaveState', 'weaveDistrib', 'weaveResult', 'weaveInspect'))  #93 (line in Coconut source)

class Union(_coconut.NamedTuple("Union", [("key", 'Key'), ("skip", 'int'), ("weaving", 'Weaving')])):  #96 (line in Coconut source)
    """
    data Union r mWoven a
    -- an operation for an effect's interpreter, after some others that are for
    --  the same effect
    """  #101 (line in Coconut source)


    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('key', 'skip', 'weaving')  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        key: Key  #96 (line in Coconut source)
        skip: int  #96 (line in Coconut source)
        weaving: Weaving  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, skip, weaving,) = _coconut.data_field_getters(3)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'skip', 'weaving'))  #96 (line in Coconut source)

@_coconut_tco  #104 (line in Coconut source)
def _distrib_nothing(m: _Identity) -> Sem[T.Any]:  #104 (line in Coconut source)
    return _coconut_tail_call_of(asSem(m.value).__fmap__)(_Identity)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_distrib_nothing)  #104 (line in Coconut source)


def _injected(op: T.Any) -> Weaving:  #107 (line in Coconut source)
    return Weaving(op, _Identity(()), _distrib_nothing, ((lambda _coconut_obj: _coconut_obj.value) if TYPE_CHECKING else _coconut.operator.attrgetter("value")), lambda x: Just(x.value))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_injected)  #107 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def weave(  #111 (line in Coconut source)
    state: T.Any,  #112 (line in Coconut source)
    distrib: _coconut.typing.Callable[[T.Any], Sem[T.Any]],  #113 (line in Coconut source)
    inspect: _coconut.typing.Callable[[T.Any], Maybe[T.Any]],  #114 (line in Coconut source)
    op: Union  #115 (line in Coconut source)
    ) -> Union:  #116 (line in Coconut source)
    """
    weave :: (Functor s, Functor n) => s () -> (forall x. s (m x) -> n (s x)) -> (forall x. s x -> Maybe x) -> Union r m a -> Union r n (s a)
    -- adds an interpreter's state to an operation that goes past it
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(op._replace)(weaving=_woven(state, distrib, inspect, op.weaving))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weave)  #111 (line in Coconut source)


if TYPE_CHECKING:  #124 (line in Coconut source)
    def _woven(state: T.Any, distrib: _coconut.typing.Callable[[T.Any], Sem[T.Any]], inspect: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], inside: Weaving) -> Weaving:  #124 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #124 (line in Coconut source)
            if _coconut.isinstance(inside, Weaving):  #124 (line in Coconut source)
                pass  #124 (line in Coconut source)
            else:  #124 (line in Coconut source)
                _coconut.match_must_be_total(inside)  #124 (line in Coconut source)
        if _coconut.isinstance(inside, Weaving) and _coconut.isinstance(inside.weaveState, _Identity) and _coconut.bool():  #132 (line in Coconut source)
            _coconut_case_op_0 = inside.weaveEffect  #132 (line in Coconut source)
            _coconut_case_before_0 = inside.weaveDistrib  #132 (line in Coconut source)
            _coconut_case_result_0 = inside.weaveResult  #132 (line in Coconut source)
            @_coconut_tco  #133 (line in Coconut source)
            def run_inside(m: T.Any) -> Sem[T.Any]:  #133 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_case_before_0(_Identity(m)).__fmap__)(((lambda _coconut_obj: _coconut_obj.value) if TYPE_CHECKING else _coconut.operator.attrgetter("value")))  #133 (line in Coconut source)

            if not TYPE_CHECKING: _coconut_lazy_annotate_def(run_inside, None, lambda: {"T": lambda: T, "Sem": lambda: Sem})  #133 (line in Coconut source)


            return Weaving(  #135 (line in Coconut source)
                _coconut_case_op_0,  #136 (line in Coconut source)
                state,  #137 (line in Coconut source)
                lambda ms: distrib(fmap(run_inside, ms)),  #138 (line in Coconut source)
                lambda xs: fmap(lambda x: _coconut_case_result_0(_Identity(x)), xs),  #139 (line in Coconut source)
                inspect)  #140 (line in Coconut source)
        if _coconut.isinstance(inside, Weaving):  #142 (line in Coconut source)
            inner = _coconut_sentinel  #142 (line in Coconut source)
            _coconut_case_op_1 = inside.weaveEffect  #142 (line in Coconut source)
            _coconut_case_before_1 = inside.weaveDistrib  #142 (line in Coconut source)
            _coconut_case_result_1 = inside.weaveResult  #142 (line in Coconut source)
            inspect_inner = inside.weaveInspect  #142 (line in Coconut source)
            return Weaving(  #143 (line in Coconut source)
                _coconut_case_op_1,  #144 (line in Coconut source)
                _Compose(fill(state, inner)),  #145 (line in Coconut source)
                lambda ms: distrib(fmap(_coconut_case_before_1, ms.value)).__fmap__(_Compose),  #146 (line in Coconut source)
                lambda xs: fmap(_coconut_case_result_1, xs.value),  #147 (line in Coconut source)
                lambda xs: inspect(xs.value).__bind__(inspect_inner))  #148 (line in Coconut source)


        # The monad:


        raise _coconut.NotImplementedError  #124 (line in Coconut source)
else:  #124 (line in Coconut source)
    @_coconut_match_params('4 state, distrib, inspect, inside', {"state": 'T.Any', "distrib": '_coconut.typing.Callable[[T.Any], Sem[T.Any]]', "inspect": '_coconut.typing.Callable[[T.Any], Maybe[T.Any]]', "inside": 'Weaving', "return": 'Weaving'})  #124 (line in Coconut source)
    def _woven(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #124 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #124 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #124 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #124 (line in Coconut source)
        # (the first interpreter's state doesn't need to be composed with anything)
        if not _coconut_match_check_0:  #132 (line in Coconut source)
            if not TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[3], Weaving)) if _coconut_match_args_len == 4 else False  #132 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #132 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("state" not in _coconut_match_kwargs) and ("distrib" not in _coconut_match_kwargs) and ("inspect" not in _coconut_match_kwargs):  #132 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[0]  #132 (line in Coconut source)
                    _coconut_match_set_name_distrib = _coconut_match_args[1]  #132 (line in Coconut source)
                    _coconut_match_set_name_inspect = _coconut_match_args[2]  #132 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[3]  #132 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_0, Weaving)):  #132 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Weaving and _coconut.len(_coconut_match_temp_0) == 5 else _coconut_match_data_fields(_coconut_match_temp_0, Weaving, 'Weaving', 5)  #132 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #132 (line in Coconut source)
                            _coconut_match_set_name_op = _coconut_match_temp_1[0]  #132 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_temp_1[1]  #132 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_1[2]  #132 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut_match_temp_1[3]  #132 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_2, _Identity):  #132 (line in Coconut source)
                                _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _Identity and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, _Identity, '_Identity', 1)  #132 (line in Coconut source)
                                if _coconut_match_temp_3 is not None:  #132 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #132 (line in Coconut source)
                                        _coconut_match_check_0 = True  #132 (line in Coconut source)
                if _coconut_match_check_0:  #132 (line in Coconut source)
                    state = _coconut_match_set_name_state  #132 (line in Coconut source)
                    distrib = _coconut_match_set_name_distrib  #132 (line in Coconut source)
                    inspect = _coconut_match_set_name_inspect  #132 (line in Coconut source)
                    op = _coconut_match_set_name_op  #132 (line in Coconut source)
                    before = _coconut_match_set_name_before  #132 (line in Coconut source)
                    result = _coconut_match_set_name_result  #132 (line in Coconut source)

                    @_coconut_tco  #133 (line in Coconut source)
                    def run_inside(m: T.Any) -> Sem[T.Any]:  #133 (line in Coconut source)
                        return _coconut_tail_call_of(before(_Identity(m)).__fmap__)(((lambda _coconut_obj: _coconut_obj.value) if TYPE_CHECKING else _coconut.operator.attrgetter("value")))  #133 (line in Coconut source)

                    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run_inside, None, lambda: {"T": lambda: T, "Sem": lambda: Sem})  #133 (line in Coconut source)


                    return Weaving(  #135 (line in Coconut source)
                        op,  #136 (line in Coconut source)
                        state,  #137 (line in Coconut source)
                        lambda ms: distrib(fmap(run_inside, ms)),  #138 (line in Coconut source)
                        lambda xs: fmap(lambda x: result(_Identity(x)), xs),  #139 (line in Coconut source)
                        inspect)  #140 (line in Coconut source)

        if not _coconut_match_check_0:  #142 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #142 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("state" not in _coconut_match_kwargs) and ("distrib" not in _coconut_match_kwargs) and ("inspect" not in _coconut_match_kwargs):  #142 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[0]  #142 (line in Coconut source)
                    _coconut_match_set_name_distrib = _coconut_match_args[1]  #142 (line in Coconut source)
                    _coconut_match_set_name_inspect = _coconut_match_args[2]  #142 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[3]  #142 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Weaving)):  #142 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Weaving and _coconut.len(_coconut_match_temp_4) == 5 else _coconut_match_data_fields(_coconut_match_temp_4, Weaving, 'Weaving', 5)  #142 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #142 (line in Coconut source)
                            _coconut_match_set_name_op = _coconut_match_temp_5[0]  #142 (line in Coconut source)
                            _coconut_match_set_name_inner = _coconut_match_temp_5[1]  #142 (line in Coconut source)
                            _coconut_match_set_name_before = _coconut_match_temp_5[2]  #142 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut_match_temp_5[3]  #142 (line in Coconut source)
                            _coconut_match_set_name_inspect_inner = _coconut_match_temp_5[4]  #142 (line in Coconut source)
                            if not _coconut_match_kwargs:  #142 (line in Coconut source)
                                _coconut_match_check_0 = True  #142 (line in Coconut source)
                if _coconut_match_check_0:  #142 (line in Coconut source)
                    state = _coconut_match_set_name_state  #142 (line in Coconut source)
                    distrib = _coconut_match_set_name_distrib  #142 (line in Coconut source)
                    inspect = _coconut_match_set_name_inspect  #142 (line in Coconut source)
                    op = _coconut_match_set_name_op  #142 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #142 (line in Coconut source)
                    before = _coconut_match_set_name_before  #142 (line in Coconut source)
                    result = _coconut_match_set_name_result  #142 (line in Coconut source)
                    inspect_inner = _coconut_match_set_name_inspect_inner  #142 (line in Coconut source)

                    return Weaving(  #143 (line in Coconut source)
                        op,  #144 (line in Coconut source)
                        _Compose(fill(state, inner)),  #145 (line in Coconut source)
                        lambda ms: distrib(fmap(before, ms.value)).__fmap__(_Compose),  #146 (line in Coconut source)
                        lambda xs: fmap(result, xs.value),  #147 (line in Coconut source)
                        lambda xs: inspect(xs.value).__bind__(inspect_inner))  #148 (line in Coconut source)






        if _coconut_match_check_0 is False:  #124 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _woven', _coconut_match_args, _coconut_match_kwargs)  #124 (line in Coconut source)




class _coconut_union__Node(_coconut.union_base):  #155 (line in Coconut source)
    __slots__ = ()  #155 (line in Coconut source)
    if TYPE_CHECKING:  #155 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Done], _coconut.typing.Type[_Op], _coconut.typing.Type[_Then], _coconut.typing.Type[_Later]], ...]]'  #155 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Node]]'  #155 (line in Coconut source)
    else:  #155 (line in Coconut source)
        _coconut_union_variants = ('_Done', '_Op', '_Then', '_Later')  #155 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Node = _coconut.class_named(_coconut_py_str('_Node'))(_coconut_union__Node)  #155 (line in Coconut source)
class _Done(_coconut_union__Node, _coconut.NamedTuple("_Done", [("x", 'T.Any')]), _coconut.union_variant):  #156 (line in Coconut source)
    __slots__ = ()  #156 (line in Coconut source)
    _coconut_is_data = True  #156 (line in Coconut source)
    __match_args__ = ('x',)  #156 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #156 (line in Coconut source)
    def __eq__(self, other):  #156 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #156 (line in Coconut source)
    def __hash__(self):  #156 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #156 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        x: T.Any  #156 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #156 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #156 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #156 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #156 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #156 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #156 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #156 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #156 (line in Coconut source)
class _Op(_coconut_union__Node, _coconut.NamedTuple("_Op", [("op", 'Union')]), _coconut.union_variant):  #157 (line in Coconut source)
    __slots__ = ()  #157 (line in Coconut source)
    _coconut_is_data = True  #157 (line in Coconut source)
    __match_args__ = ('op',)  #157 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #157 (line in Coconut source)
    def __eq__(self, other):  #157 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #157 (line in Coconut source)
    def __hash__(self):  #157 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #157 (line in Coconut source)
    if not TYPE_CHECKING:  #157 (line in Coconut source)
        op: Union  #157 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #157 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #157 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #157 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #157 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #157 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op,) = _coconut.data_field_getters(1)  #157 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #157 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op',))  #157 (line in Coconut source)
class _Then(_coconut_union__Node, _coconut.NamedTuple("_Then", [("m", '_Action'), ("frames", '_Frames')]), _coconut.union_variant):  #158 (line in Coconut source)
    __slots__ = ()  #158 (line in Coconut source)
    _coconut_is_data = True  #158 (line in Coconut source)
    __match_args__ = ('m', 'frames')  #158 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #158 (line in Coconut source)
    def __eq__(self, other):  #158 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #158 (line in Coconut source)
    def __hash__(self):  #158 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #158 (line in Coconut source)
    if not TYPE_CHECKING:  #158 (line in Coconut source)
        m: _Action  #158 (line in Coconut source)
        frames: _Frames  #158 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #158 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #158 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #158 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #158 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #158 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m, frames,) = _coconut.data_field_getters(2)  #158 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #158 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m', 'frames'))  #158 (line in Coconut source)
class _Later(_coconut_union__Node, _coconut.NamedTuple("_Later", [("program", '_coconut.typing.Callable[[], _Action]')]), _coconut.union_variant):  #159 (line in Coconut source)
    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ('program',)  #159 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        program: _coconut.typing.Callable[[], _Action]  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (program,) = _coconut.data_field_getters(1)  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('program',))  #159 (line in Coconut source)


if TYPE_CHECKING:  #155 (line in Coconut source)
    _Node: _coconut.typing.TypeAlias = _Done | _Op | _Then | _Later  #155 (line in Coconut source)
else:  #155 (line in Coconut source)
    _coconut_union__Node.__union_variants__ = (_Done, _Op, _Then, _Later)  #155 (line in Coconut source)
    _coconut_union__Node.__union__ = _coconut_union__Node  #155 (line in Coconut source)
    _Node = _coconut_union__Node  #155 (line in Coconut source)

class _Rope(_coconut.NamedTuple("_Rope", [("frames", '_Frames')])):  #162 (line in Coconut source)
    """Some frames, as one frame, so that adding them to others takes constant time."""  #163 (line in Coconut source)


    __slots__ = ()  #162 (line in Coconut source)
    _coconut_is_data = True  #162 (line in Coconut source)
    __match_args__ = ('frames',)  #162 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #162 (line in Coconut source)
    def __eq__(self, other):  #162 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #162 (line in Coconut source)
    def __hash__(self):  #162 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #162 (line in Coconut source)
    if not TYPE_CHECKING:  #162 (line in Coconut source)
        frames: _Frames  #162 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #162 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #162 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #162 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #162 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #162 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (frames,) = _coconut.data_field_getters(1)  #162 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #162 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('frames',))  #162 (line in Coconut source)

class _Operation(_coconut.NamedTuple("_Operation", [("op", 'Union'), ("frames", '_Frames')])):  #166 (line in Coconut source)
    """An operation, and the frames that come after it."""  #167 (line in Coconut source)


    __slots__ = ()  #166 (line in Coconut source)
    _coconut_is_data = True  #166 (line in Coconut source)
    __match_args__ = ('op', 'frames')  #166 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #166 (line in Coconut source)
    def __eq__(self, other):  #166 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #166 (line in Coconut source)
    def __hash__(self):  #166 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #166 (line in Coconut source)
    if not TYPE_CHECKING:  #166 (line in Coconut source)
        op: Union  #166 (line in Coconut source)
        frames: _Frames  #166 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #166 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #166 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #166 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #166 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #166 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op, frames,) = _coconut.data_field_getters(2)  #166 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #166 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op', 'frames'))  #166 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #170 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #178 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #180 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #183 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #205 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #212 (line in Coconut source)
if TYPE_CHECKING:  #170 (line in Coconut source)
    class _coconut_data_fields_Sem(_coconut.typing.Tuple['_Node'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #170 (line in Coconut source)
        __match_args__ = ('node',)  #170 (line in Coconut source)
        def __new__(cls, node: '_Node') -> 'Sem[_coconut.typing.Any]':  #170 (line in Coconut source)
            raise _coconut.NotImplementedError()  #170 (line in Coconut source)
        @_coconut.property  #170 (line in Coconut source)
        def node(self) -> '_Node':  #170 (line in Coconut source)
            raise _coconut.NotImplementedError()  #170 (line in Coconut source)
else:  #170 (line in Coconut source)
    class _coconut_data_fields_Sem(_coconut.NamedTuple("Sem", [("node", '_Node')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #170 (line in Coconut source)
        __slots__ = ()  #170 (line in Coconut source)
class Sem(_coconut_data_fields_Sem[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #170 (line in Coconut source)
    """
    newtype Sem (r :: EffectRow) a
    -- a program with effects. Which ones isn't part of the type here, so using
    --  one that nothing interprets is an error when it's run
    """  #175 (line in Coconut source)

    __slots__ = ()  #170 (line in Coconut source)
    _coconut_is_data = True  #170 (line in Coconut source)
    __match_args__ = ('node',)  #170 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #170 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #170 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #170 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #170 (line in Coconut source)
    def __eq__(self, other):  #170 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #170 (line in Coconut source)
    def __hash__(self):  #170 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #170 (line in Coconut source)
    if not TYPE_CHECKING:  #170 (line in Coconut source)
        node: _Node  #170 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #170 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #170 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #170 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #170 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #170 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (node,) = _coconut.data_field_getters(1)  #170 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #170 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #170 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #170 (line in Coconut source)
        __iter_getitem__ = None  #170 (line in Coconut source)

    @staticmethod  #177 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Sem[_coconut_typevar_B_0]:  #178 (line in Coconut source)
        return Sem(_Done(x))  #178 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> Sem[_coconut_typevar_B_1]:  #180 (line in Coconut source)
        return Sem(_Then(self, (lambda x: Sem(_Done(func(x))), None)))  #181 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Action[_coconut_typevar_B_2]]) -> Sem[_coconut_typevar_B_2]:  #183 (line in Coconut source)
        return Sem(  #183 (line in Coconut source)
            _Then(self, (func, None)))  #184 (line in Coconut source)


    @staticmethod  #187 (line in Coconut source)
    @_coconut_tco  #188 (line in Coconut source)
    def __liftIO__(io: T.Any) -> Sem[T.Any]:  #188 (line in Coconut source)
        return _coconut_tail_call_of(embed)(io)  #188 (line in Coconut source)


    @staticmethod  #190 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    def __fail__(msg: str) -> Sem[T.Any]:  #191 (line in Coconut source)
        from prelude.Polysemy.Fail import Fail  #192 (line in Coconut source)
        return _coconut_tail_call_of(send)(Fail(msg))  #193 (line in Coconut source)


    @staticmethod  #195 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    def __mfix__(func: _coconut.typing.Callable[[_coconut.typing.Callable[[], T.Any]], T.Any]) -> Sem[T.Any]:  #196 (line in Coconut source)
        from prelude.Polysemy.Fixpoint import Fixpoint  #197 (line in Coconut source)
        return _coconut_tail_call_of(send)(Fixpoint(func))  #198 (line in Coconut source)


    @staticmethod  #200 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    def __empty__() -> Sem[T.Any]:  #201 (line in Coconut source)
        from prelude.Polysemy.NonDet import Empty  #202 (line in Coconut source)
        return _coconut_tail_call_of(send)(Empty())  #203 (line in Coconut source)


    @_coconut_tco  #205 (line in Coconut source)
    def __alt__(self, other: Action[_coconut_typevar_B_3]) -> Sem[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #205 (line in Coconut source)
        from prelude.Polysemy.NonDet import Choose  #206 (line in Coconut source)
        return _coconut_tail_call_of(send)(Choose(self, other))  #207 (line in Coconut source)


    @staticmethod  #209 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    def __mempty__() -> Sem[T.Any]:  #210 (line in Coconut source)
        return _coconut_tail_call_of(Sem.__pure__)(mempty)  #210 (line in Coconut source)


    @_coconut_tco  #212 (line in Coconut source)
    def __mappend__(  #212 (line in Coconut source)
        self, other: Action[_coconut_typevar_B_4]) -> Sem[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_4]]:  #213 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #212 (line in Coconut source)
            mappend, self, other)  #213 (line in Coconut source)


    def __repr__(self) -> str:  #216 (line in Coconut source)
        return "<Sem>"  #216 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('node',))  #216 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #219 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #243 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #245 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #247 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #249 (line in Coconut source)
class Effect(Monadic[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #219 (line in Coconut source)
    """
    type Effect = (Type -> Type) -> Type -> Type
    -- the base class of effects, which have operations, each a data type that
    --  says what it results in:

        class Teletype[A](Effect[A]):
            '''Talking to someone.'''

        data ReadTTY() from Teletype[str]
        data WriteTTY(line: str) from Teletype[Unit]

    --  They're actions themselves, so there's no need for Haskell's makeSem:

        @do
        async def echo() -> Sem[Unit]:
            line = await ReadTTY()
            return send(WriteTTY(line))
    """  #237 (line in Coconut source)

    def __operation__(self) -> (_coconut.typing.Tuple[Key, T.Any]):  #239 (line in Coconut source)
        """Which effect this is an operation of, and what to give its interpreter."""  #240 (line in Coconut source)
        return (effectOf(type(self)), self)  #241 (line in Coconut source)


    @_coconut_tco  #243 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], Action[_coconut_typevar_B_5]]) -> Sem[_coconut_typevar_B_5]:  #243 (line in Coconut source)
        return _coconut_tail_call_of(send(self).__bind__)(func)  #243 (line in Coconut source)


    @_coconut_tco  #245 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_6]) -> Sem[_coconut_typevar_B_6]:  #245 (line in Coconut source)
        return _coconut_tail_call_of(send(self).__fmap__)(func)  #245 (line in Coconut source)


    @_coconut_tco  #247 (line in Coconut source)
    def __alt__(self, other: Action[_coconut_typevar_B_7]) -> Sem[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_7]]:  #247 (line in Coconut source)
        return _coconut_tail_call_of(send(self).__alt__)(other)  #247 (line in Coconut source)


    @_coconut_tco  #249 (line in Coconut source)
    def __mappend__(self,  #249 (line in Coconut source)
        other: Action[_coconut_typevar_B_8]) -> Sem[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_8]]:  #250 (line in Coconut source)
        return _coconut_tail_call_of(send(self).__mappend__)(  #249 (line in Coconut source)
            other)  #250 (line in Coconut source)

    # (what an action that starts with an operation goes on with is a Sem)

    __pure__ = staticmethod(Sem.__pure__)  #254 (line in Coconut source)
    __liftIO__ = staticmethod(Sem.__liftIO__)  #255 (line in Coconut source)
    __fail__ = staticmethod(Sem.__fail__)  #256 (line in Coconut source)
    __empty__ = staticmethod(Sem.__empty__)  #257 (line in Coconut source)
    __mempty__ = staticmethod(Sem.__mempty__)  #258 (line in Coconut source)


    #: what interpreters take: a program, or one operation
    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #258 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #258 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #262 (line in Coconut source)
if TYPE_CHECKING:  #262 (line in Coconut source)
    Action = _coconut.TypeAliasType("Action", '_coconut.typing.Union[Sem[_coconut_typevar_A_2], Effect[_coconut_typevar_A_2]]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #262 (line in Coconut source)
else:  #262 (line in Coconut source)
    Action = _coconut_type_alias('Action', '_coconut.typing.Union[Sem[_coconut_typevar_A_2], Effect[_coconut_typevar_A_2]]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #262 (line in Coconut source)



@memoize()  #265 (line in Coconut source)
@_coconut_lazy_annotated  #266 (line in Coconut source)
def effectOf(op: type) -> type:  #266 (line in Coconut source)
    """The effect that a type of operation is one of."""  #267 (line in Coconut source)
    return next((cls for cls in op.__mro__ if Effect in cls.__bases__), op)  #268 (line in Coconut source)



def keyOf(effect: T.Any) -> Key:  #271 (line in Coconut source)
    """An effect's key, given it with or without its type arguments."""  #272 (line in Coconut source)
    return effect if (_coconut.isinstance)(effect, tuple) else type_parts(effect)[0]  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyOf)  #271 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def nameOf(key: Key) -> str:  #276 (line in Coconut source)
    """An effect's name, for errors."""  #277 (line in Coconut source)
    if (_coconut.isinstance)(key, tuple):  #280 (line in Coconut source)
        return f"{nameOf(key[1])} ({key[0]})"  #279 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(key, "__name__", repr(key))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nameOf)  #276 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #285 (line in Coconut source)

def send(op: Effect[_coconut_typevar_A_3]) -> Sem[_coconut_typevar_A_3]:  #285 (line in Coconut source)
    """
    send :: Member e r => e (Sem r) a -> Sem r a
    -- an operation as a program. (Operations are also actions themselves.)
    """  #289 (line in Coconut source)
    _coconut_where_key_0, _coconut_where_operation_0 = op.__operation__()  #291 (line in Coconut source)


    return Sem(_Op(Union(_coconut_where_key_0, 0, _injected(_coconut_where_operation_0))))  #290 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(send)  #285 (line in Coconut source)


_null: Sem[T.Any] = Sem(_Done(None))  #294 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #294 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def asSem(m: T.Any) -> Sem[T.Any]:  #297 (line in Coconut source)
    """An action as a Sem, resolving placeholders such as pure(x), and sending operations."""  #298 (line in Coconut source)
    if (_coconut.isinstance)(m, Sem):  #301 (line in Coconut source)
        return m  #301 (line in Coconut source)
    if (_coconut.isinstance)(m, Effect):  #303 (line in Coconut source)
        return _coconut_tail_call_of(send)(m)  #302 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _null)  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asSem)  #297 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #308 (line in Coconut source)
if TYPE_CHECKING:  #308 (line in Coconut source)
    class _coconut_data_fields_Embed(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_4]):  #308 (line in Coconut source)
        __match_args__ = ('unEmbed',)  #308 (line in Coconut source)
        def __new__(cls, unEmbed: 'T.Any') -> 'Embed[_coconut.typing.Any]':  #308 (line in Coconut source)
            raise _coconut.NotImplementedError()  #308 (line in Coconut source)
        @_coconut.property  #308 (line in Coconut source)
        def unEmbed(self) -> 'T.Any':  #308 (line in Coconut source)
            raise _coconut.NotImplementedError()  #308 (line in Coconut source)
else:  #308 (line in Coconut source)
    class _coconut_data_fields_Embed(_coconut.NamedTuple("Embed", [("unEmbed", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_4]):  #308 (line in Coconut source)
        __slots__ = ()  #308 (line in Coconut source)
class Embed(_coconut_data_fields_Embed[_coconut_typevar_A_4], Effect[_coconut_typevar_A_4], _coconut.typing.Generic[_coconut_typevar_A_4]):  #308 (line in Coconut source)
    """
    newtype Embed m (z :: Type -> Type) a where
        Embed :: { unEmbed :: m a } -> Embed m z a
    -- an action of another monad, such as IO
    """  #313 (line in Coconut source)


    __slots__ = ()  #308 (line in Coconut source)
    _coconut_is_data = True  #308 (line in Coconut source)
    __match_args__ = ('unEmbed',)  #308 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #308 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #308 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #308 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #308 (line in Coconut source)
    def __eq__(self, other):  #308 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #308 (line in Coconut source)
    def __hash__(self):  #308 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #308 (line in Coconut source)
    if not TYPE_CHECKING:  #308 (line in Coconut source)
        unEmbed: T.Any  #308 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #308 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #308 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #308 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #308 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #308 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #308 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unEmbed,) = _coconut.data_field_getters(1)  #308 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #308 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #308 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #308 (line in Coconut source)
        __iter_getitem__ = None  #308 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unEmbed',))  #308 (line in Coconut source)

@_coconut_tco  #316 (line in Coconut source)
def embed(m: T.Any) -> Sem[T.Any]:  #316 (line in Coconut source)
    """
    embed :: Member (Embed m) r => m a -> Sem r a
    -- (for IO, liftIO does the same)
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of(send)(Embed(m))  #321 (line in Coconut source)


# Going through a program:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embed)  #316 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def _first(frame: T.Any, rest: _Frames) -> (_coconut.typing.Tuple[T.Any, _Frames]):  #327 (line in Coconut source)
    """A function to go on with, and the frames after it."""  #328 (line in Coconut source)
    while True:  #327 (line in Coconut source)
        if not (_coconut.isinstance)(frame, _Rope):  #329 (line in Coconut source)
            return (frame, rest)  #330 (line in Coconut source)
        inner, others = frame.frames  #331 (line in Coconut source)
        try:  #332 (line in Coconut source)
            _coconut_tre_check_0 = _first is _coconut_recursive_func_0  #332 (line in Coconut source)
        except _coconut.NameError:  #332 (line in Coconut source)
            _coconut_tre_check_0 = False  #332 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #332 (line in Coconut source)
            (frame, rest,) = (inner, rest if others is None else (_Rope(others), rest),)  #332 (line in Coconut source)
            continue  #332 (line in Coconut source)
        else:  #332 (line in Coconut source)
            return _coconut_tail_call_of(_first)(inner, rest if others is None else (_Rope(others), rest))  #332 (line in Coconut source)
        return None  #327 (line in Coconut source)


_coconut_recursive_func_0 = _first  #327 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #327 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def _view(m: Sem[T.Any], frames: _Frames) -> _coconut.typing.Union[_Done, _Operation]:  #335 (line in Coconut source)
    """What a program does first."""  #336 (line in Coconut source)
    while True:  #335 (line in Coconut source)
        _coconut_case_match_to_0 = m.node  #336 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #338 (line in Coconut source)
        if TYPE_CHECKING:  #338 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #338 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut.unmatched  #338 (line in Coconut source)
            _coconut_match_set_name_more = _coconut.unmatched  #338 (line in Coconut source)
            inner = _coconut.unmatched  #338 (line in Coconut source)
            more = _coconut.unmatched  #338 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Then):  #338 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Then and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, _Then, '_Then', 2)  #338 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #338 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_6[0]  #338 (line in Coconut source)
                _coconut_match_set_name_more = _coconut_match_temp_6[1]  #338 (line in Coconut source)
                _coconut_case_match_check_0 = True  #338 (line in Coconut source)
        if _coconut_case_match_check_0:  #338 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #338 (line in Coconut source)
            more = _coconut_match_set_name_more  #338 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #338 (line in Coconut source)
            try:  #339 (line in Coconut source)
                _coconut_tre_check_0 = _view is _coconut_recursive_func_1  #339 (line in Coconut source)
            except _coconut.NameError:  #339 (line in Coconut source)
                _coconut_tre_check_0 = False  #339 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #339 (line in Coconut source)
                (m, frames,) = (asSem(inner), more if frames is None else (_Rope(more), frames),)  #339 (line in Coconut source)
                continue  #339 (line in Coconut source)
            else:  #339 (line in Coconut source)
                return _coconut_tail_call_of(_view)(asSem(inner), more if frames is None else (_Rope(more), frames))  #339 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #340 (line in Coconut source)
            if TYPE_CHECKING:  #340 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #340 (line in Coconut source)
                _coconut_match_set_name_op = _coconut.unmatched  #340 (line in Coconut source)
                op = _coconut.unmatched  #340 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Op):  #340 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Op and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Op, '_Op', 1)  #340 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #340 (line in Coconut source)
                    _coconut_match_set_name_op = _coconut_match_temp_7[0]  #340 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #340 (line in Coconut source)
            if _coconut_case_match_check_0:  #340 (line in Coconut source)
                op = _coconut_match_set_name_op  #340 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #340 (line in Coconut source)
                return _Operation(op, frames)  #341 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #342 (line in Coconut source)
            if TYPE_CHECKING:  #342 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #342 (line in Coconut source)
                _coconut_match_set_name_program = _coconut.unmatched  #342 (line in Coconut source)
                program = _coconut.unmatched  #342 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Later):  #342 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Later and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Later, '_Later', 1)  #342 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #342 (line in Coconut source)
                    _coconut_match_set_name_program = _coconut_match_temp_8[0]  #342 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #342 (line in Coconut source)
            if _coconut_case_match_check_0:  #342 (line in Coconut source)
                program = _coconut_match_set_name_program  #342 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #342 (line in Coconut source)
                try:  #343 (line in Coconut source)
                    _coconut_tre_check_0 = _view is _coconut_recursive_func_1  #343 (line in Coconut source)
                except _coconut.NameError:  #343 (line in Coconut source)
                    _coconut_tre_check_0 = False  #343 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #343 (line in Coconut source)
                    (m, frames,) = (asSem(program()), frames,)  #343 (line in Coconut source)
                    continue  #343 (line in Coconut source)
                else:  #343 (line in Coconut source)
                    return _coconut_tail_call_of(_view)(asSem(program()), frames)  #343 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #344 (line in Coconut source)
            if TYPE_CHECKING:  #344 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #344 (line in Coconut source)
                _coconut_match_set_name_done = _coconut.unmatched  #344 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #344 (line in Coconut source)
                done = _coconut.unmatched  #344 (line in Coconut source)
                x = _coconut.unmatched  #344 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Done):  #344 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_case_match_to_0  #344 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Done and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Done, '_Done', 1)  #344 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #344 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9[0]  #344 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #344 (line in Coconut source)
            if _coconut_case_match_check_0:  #344 (line in Coconut source)
                done = _coconut_match_set_name_done  #344 (line in Coconut source)
                x = _coconut_match_set_name_x  #344 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #344 (line in Coconut source)
                if frames is None:  #345 (line in Coconut source)
                    return done  #346 (line in Coconut source)
                func, rest = _first(*frames)  #347 (line in Coconut source)
                try:  #348 (line in Coconut source)
                    _coconut_tre_check_0 = _view is _coconut_recursive_func_1  #348 (line in Coconut source)
                except _coconut.NameError:  #348 (line in Coconut source)
                    _coconut_tre_check_0 = False  #348 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #348 (line in Coconut source)
                    (m, frames,) = (asSem(func(x)), rest,)  #348 (line in Coconut source)
                    continue  #348 (line in Coconut source)
                else:  #348 (line in Coconut source)
                    return _coconut_tail_call_of(_view)(asSem(func(x)), rest)  #348 (line in Coconut source)



        if _coconut_case_match_check_0 is False:  #337 (line in Coconut source)
            if TYPE_CHECKING:  #337 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #337 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _Then) or _coconut.isinstance(_coconut_case_match_to_0, _Op) or _coconut.isinstance(_coconut_case_match_to_0, _Later) or _coconut.isinstance(_coconut_case_match_to_0, _Done):  #337 (line in Coconut source)
                    _coconut.match_already_handled()  #337 (line in Coconut source)
                else:  #337 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #337 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #337 (line in Coconut source)
                assert not _coconut.isinstance(m.node, (_Then, _Op, _Later, _Done))  #337 (line in Coconut source)
        return None  #335 (line in Coconut source)
_coconut_recursive_func_1 = _view  #335 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_view)  #335 (line in Coconut source)


def stepping(  #351 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], _Action],  #352 (line in Coconut source)
    step: _coconut.typing.Callable[[Union, _coconut.typing.Callable[[T.Any], Sem[T.Any]]], _Action],  #353 (line in Coconut source)
    m: _Action  #354 (line in Coconut source)
    ) -> Sem[T.Any]:  #355 (line in Coconut source)
    """
    An interpreter, given what to do with a program's result, and with its first
    operation and the rest of the program, which is a function of the operation's
    result.
    """  #360 (line in Coconut source)

    @_coconut_tco  #362 (line in Coconut source)
    def first() -> _Action:  #362 (line in Coconut source)
        _coconut_case_match_to_1 = _view(asSem(m), None)  #363 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #364 (line in Coconut source)
        if TYPE_CHECKING:  #364 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #364 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #364 (line in Coconut source)
            x = _coconut.unmatched  #364 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Done):  #364 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Done and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Done, '_Done', 1)  #364 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #364 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10[0]  #364 (line in Coconut source)
                _coconut_case_match_check_1 = True  #364 (line in Coconut source)
        if _coconut_case_match_check_1:  #364 (line in Coconut source)
            x = _coconut_match_set_name_x  #364 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #364 (line in Coconut source)
            return _coconut_tail_call_of(done)(x)  #365 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #366 (line in Coconut source)
            if TYPE_CHECKING:  #366 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #366 (line in Coconut source)
                _coconut_match_set_name_op = _coconut.unmatched  #366 (line in Coconut source)
                _coconut_match_set_name_frames = _coconut.unmatched  #366 (line in Coconut source)
                op = _coconut.unmatched  #366 (line in Coconut source)
                frames = _coconut.unmatched  #366 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _Operation):  #366 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Operation and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _Operation, '_Operation', 2)  #366 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #366 (line in Coconut source)
                    _coconut_match_set_name_op = _coconut_match_temp_11[0]  #366 (line in Coconut source)
                    _coconut_match_set_name_frames = _coconut_match_temp_11[1]  #366 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #366 (line in Coconut source)
            if _coconut_case_match_check_1:  #366 (line in Coconut source)
                op = _coconut_match_set_name_op  #366 (line in Coconut source)
                frames = _coconut_match_set_name_frames  #366 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #366 (line in Coconut source)
                return _coconut_tail_call_of(step)(op, lambda x: (  #367 (line in Coconut source)
                    Sem(_Done(x))  #368 (line in Coconut source)
                    if frames is None  #369 (line in Coconut source)
                    else Sem(_Then(Sem(_Done(x)), frames))))  #370 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #363 (line in Coconut source)
            if TYPE_CHECKING:  #363 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #363 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _Done) or _coconut.isinstance(_coconut_case_match_to_1, _Operation):  #363 (line in Coconut source)
                    _coconut.match_already_handled()  #363 (line in Coconut source)
                else:  #363 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #363 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #363 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(first, None, lambda: {"_Action": lambda: _Action})  #362 (line in Coconut source)


    return Sem(_Later(first))  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stepping)  #351 (line in Coconut source)


def forward(op: Union) -> Sem[T.Any]:  #376 (line in Coconut source)
    return Sem(_Op(op))  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forward)  #376 (line in Coconut source)


def isFor(key: Key, op: Union) -> bool:  #379 (line in Coconut source)
    """If an operation is for the interpreter of an effect that it has gotten to."""  #380 (line in Coconut source)
    return op.skip == 0 and op.key == key  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isFor)  #379 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def past(key: Key, op: Union) -> Union:  #384 (line in Coconut source)
    """
    decomp :: Union (e ': r) m a -> Either (Union r m a) (Weaving e m a)
    -- an operation that isn't for this interpreter, on its other side
    """  #388 (line in Coconut source)
    if op.key == key:  #389 (line in Coconut source)
        return _coconut_tail_call_of(op._replace)(skip=op.skip - 1)  #389 (line in Coconut source)
    return op  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(past)  #384 (line in Coconut source)


def raised(keys: _coconut.typing.Iterable[Key], op: Union) -> Union:  #392 (line in Coconut source)
    """
    weaken :: Union r m a -> Union (e ': r) m a
    -- an operation that isn't for the next interpreters of some effects
    """  #396 (line in Coconut source)
    return reduce(lambda u, key: u._replace(skip=u.skip + 1) if u.key == key else u, keys, op)  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(raised)  #392 (line in Coconut source)


@_coconut_tco  #400 (line in Coconut source)
def hoist(func: _Interpreter, op: Union) -> Union:  #400 (line in Coconut source)
    """
    hoist :: (forall x. m x -> n x) -> Union r m a -> Union r n a
    """  #403 (line in Coconut source)
    return _coconut_tail_call_of(op._replace)(weaving=op.weaving.hoist(func))  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoist)  #400 (line in Coconut source)


@_coconut_tco  #407 (line in Coconut source)
def interpreting(  #407 (line in Coconut source)
    key: Key,  #408 (line in Coconut source)
    own: _coconut.typing.Callable[[Weaving], _Action],  #409 (line in Coconut source)
    others: _coconut.typing.Callable[[Union], Union],  #410 (line in Coconut source)
    m: _Action  #411 (line in Coconut source)
    ) -> Sem[T.Any]:  #412 (line in Coconut source)
    """
    An interpreter without a state, given what to do for its effect's
    operations, and how to pass on the others.
    """  #416 (line in Coconut source)
    _coconut_where_go_0 = _coconut_partial(interpreting, key, own, others)  #418 (line in Coconut source)
    _coconut_where_step_0 = lambda op, rest: (  #419 (line in Coconut source)
        asSem(own(op.weaving))  #420 (line in Coconut source)
        if isFor(key, op)  #421 (line in Coconut source)
        else forward(others(hoist(_coconut_where_go_0, op)))  #422 (line in Coconut source)
        ).__bind__(lambda x: _coconut_where_go_0(rest(x)))  #423 (line in Coconut source)


    return _coconut_tail_call_of(stepping)(Sem.__pure__, _coconut_where_step_0, m)  #417 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpreting)  #407 (line in Coconut source)


@_coconut_tco  #426 (line in Coconut source)
def hoistSem(func: _coconut.typing.Callable[[Union], Union], m: _Action) -> Sem[T.Any]:  #426 (line in Coconut source)
    """
    hoistSem :: (forall x. Union r (Sem r) x -> Union r' (Sem r') x) -> Sem r a -> Sem r' a
    """  #429 (line in Coconut source)
    return _coconut_tail_call_of(stepping)(  #430 (line in Coconut source)
        Sem.__pure__,  #431 (line in Coconut source)
        lambda op, rest: forward(hoist(_coconut_partial(hoistSem, func), func(op))).__bind__(  #432 (line in Coconut source)
            lambda x: hoistSem(func, rest(x))),  #433 (line in Coconut source)
        m)  #435 (line in Coconut source)


# Which interpreter an operation is for:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistSem)  #426 (line in Coconut source)


@_coconut_tco  #442 (line in Coconut source)
def raise_(effect: T.Any, m: _Action) -> Sem[T.Any]:  #442 (line in Coconut source)
    """
    raise :: Sem r a -> Sem (e ': r) a
    -- the next interpreter of an effect won't handle m's operations, but the
    --  one after that will. (That's only needed for a program that's put
    --  inside of one with an effect of its own, which m also uses.) As in
    --  the functions below, that can also be a list of effects
    """  #449 (line in Coconut source)
    return _coconut_tail_call_of(hoistSem)(_coconut_partial(raised, keysOf(effect)), m)  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(raise_)  #442 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def raiseUnder(first: T.Any, effect: T.Any, m: _Action) -> Sem[T.Any]:  #453 (line in Coconut source)
    """
    raiseUnder :: Sem (e1 ': r) a -> Sem (e1 ': e2 ': r) a
    -- like raise_(effect, m), for when m is about to have its first effect
    --  interpreted, in terms of the other one, which can even be the same
    """  #458 (line in Coconut source)
    return _coconut_tail_call_of(hoistSem)(lambda op: op if isFor(keyOf(first), op) else raised(keysOf(effect), op), m)  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(raiseUnder)  #453 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def subsume(effect: T.Any, m: _Action) -> Sem[T.Any]:  #462 (line in Coconut source)
    """
    subsume :: Member e r => Sem (e ': r) a -> Sem r a
    -- the opposite of raise_: interprets an effect by using the one that's
    --  there already
    """  #467 (line in Coconut source)
    return _coconut_tail_call_of(hoistSem)(lambda op: op if isFor(keyOf(effect), op) else past(keyOf(effect), op), m)  #468 (line in Coconut source)


# Interpreting operations that have no actions inside them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subsume)  #462 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def interpretWeaving(  #474 (line in Coconut source)
    effect: T.Any,  #475 (line in Coconut source)
    handler: _coconut.typing.Callable[[Weaving], _Action],  #476 (line in Coconut source)
    m: _Action  #477 (line in Coconut source)
    ) -> Sem[T.Any]:  #478 (line in Coconut source)
    """
    interpretWeaving :: (forall x. Weaving e (Sem (e : r)) x -> Sem r x) -> InterpreterFor e r
    """  #481 (line in Coconut source)
    _coconut_where_key_1 = keyOf(effect)  #483 (line in Coconut source)


    return _coconut_tail_call_of(interpreting)(_coconut_where_key_1, handler, _coconut_partial(past, _coconut_where_key_1), m)  #482 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpretWeaving)  #474 (line in Coconut source)


@_coconut_tco  #486 (line in Coconut source)
def _simply(handler: _coconut.typing.Callable[[T.Any], _Action], op: Weaving) -> Sem[T.Any]:  #486 (line in Coconut source)
    return _coconut_tail_call_of(asSem(handler(op.weaveEffect)).__fmap__)(op.finish)  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simply)  #486 (line in Coconut source)


@_coconut_tco  #490 (line in Coconut source)
def interpret(effect: T.Any, handler: _coconut.typing.Callable[[T.Any], _Action], m: _Action) -> Sem[T.Any]:  #490 (line in Coconut source)
    """
    interpret :: FirstOrder e "interpret" => (forall rInitial x. e (Sem rInitial) x -> Sem r x) -> Sem (e ': r) a -> Sem r a
    -- handles an effect, given what to do for each of its operations. For ones
    --  with actions inside them, use interpretH
    """  #495 (line in Coconut source)
    return _coconut_tail_call_of(interpretWeaving)(effect, _coconut_partial(_simply, handler), m)  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpret)  #490 (line in Coconut source)


@_coconut_tco  #499 (line in Coconut source)
def reinterpret(  #499 (line in Coconut source)
    effect: T.Any,  #500 (line in Coconut source)
    into: T.Any,  #501 (line in Coconut source)
    handler: _coconut.typing.Callable[[T.Any], _Action],  #502 (line in Coconut source)
    m: _Action  #503 (line in Coconut source)
    ) -> Sem[T.Any]:  #504 (line in Coconut source)
    """
    reinterpret :: FirstOrder e1 "reinterpret" => (forall rInitial x. e1 (Sem rInitial) x -> Sem (e2 ': r) x) -> Sem (e1 ': r) a -> Sem (e2 ': r) a
    -- handles an effect with another one (or a list of them), which then has
    --  to be interpreted itself. m's own uses of that one aren't affected
    """  #509 (line in Coconut source)
    _coconut_where_key_2 = keyOf(effect)  #511 (line in Coconut source)


    return _coconut_tail_call_of(interpreting)(_coconut_where_key_2, _coconut_partial(_simply, handler), _coconut_base_compose(_coconut_partial(past, _coconut_where_key_2), (_coconut_partial(raised, keysOf(into)), 0, False)), m)  #510 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(reinterpret)  #499 (line in Coconut source)


def keysOf(effects: T.Any) -> _coconut.typing.Sequence[Key]:  #514 (line in Coconut source)
    return [keyOf(e) for e in effects] if (_coconut.isinstance)(effects, list) else [keyOf(effects),]  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keysOf)  #514 (line in Coconut source)


@_coconut_tco  #518 (line in Coconut source)
def intercept(effect: T.Any, handler: _coconut.typing.Callable[[T.Any], _Action], m: _Action) -> Sem[T.Any]:  #518 (line in Coconut source)
    """
    intercept :: (Member e r, FirstOrder e "intercept") => (forall x rInitial. e (Sem rInitial) x -> Sem r x) -> Sem r a -> Sem r a
    -- changes what an effect's operations do, without interpreting it: the
    --  handler can go on using the effect
    """  #523 (line in Coconut source)
    return _coconut_tail_call_of(interpreting)(keyOf(effect), _coconut_partial(_simply, handler), ident, m)  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intercept)  #518 (line in Coconut source)


@_coconut_tco  #527 (line in Coconut source)
def rewrite(  #527 (line in Coconut source)
    effect: T.Any,  #528 (line in Coconut source)
    into: T.Any,  #529 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], Effect[T.Any]],  #530 (line in Coconut source)
    m: _Action  #531 (line in Coconut source)
    ) -> Sem[T.Any]:  #532 (line in Coconut source)
    """
    rewrite :: (forall rInitial x. e1 (Sem rInitial) x -> e2 (Sem rInitial) x) -> Sem (e1 ': r) a -> Sem (e2 ': r) a
    -- turns each of an effect's operations into one of another effect's
    """  #536 (line in Coconut source)
    _coconut_where_key_3 = keyOf(effect)  #543 (line in Coconut source)


    return _coconut_tail_call_of(hoistSem)(  #537 (line in Coconut source)
        lambda op: _as_operation(func, op) if isFor(_coconut_where_key_3, op) else raised(  #538 (line in Coconut source)
            keysOf(into), past(_coconut_where_key_3, op)),  #539 (line in Coconut source)
        m)  #541 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rewrite)  #527 (line in Coconut source)


@_coconut_tco  #546 (line in Coconut source)
def transform(effect: T.Any, func: _coconut.typing.Callable[[T.Any], Effect[T.Any]], m: _Action) -> Sem[T.Any]:  #546 (line in Coconut source)
    """
    transform :: Member e2 r => (forall rInitial x. e1 (Sem rInitial) x -> e2 (Sem rInitial) x) -> Sem (e1 ': r) a -> Sem r a
    -- like rewrite, into an effect that there already is
    """  #550 (line in Coconut source)
    _coconut_where_key_4 = keyOf(effect)  #554 (line in Coconut source)


    return _coconut_tail_call_of(hoistSem)(  #551 (line in Coconut source)
        lambda op: _as_operation(func, op) if isFor(_coconut_where_key_4, op) else past(_coconut_where_key_4, op), m)  #552 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(transform)  #546 (line in Coconut source)


@_coconut_tco  #557 (line in Coconut source)
def rekeyed(old: Key, new: Key, op: Union) -> Union:  #557 (line in Coconut source)
    """
    An operation of one key as one of another, for the interpreter that there is
    after this one of the old key.
    """  #561 (line in Coconut source)
    if isFor(old, op):  #562 (line in Coconut source)
        return _coconut_tail_call_of(op._replace)(key=new)  #562 (line in Coconut source)
    return _coconut_tail_call_of(past)(old, op)  #562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rekeyed)  #557 (line in Coconut source)


def _as_operation(func: _coconut.typing.Callable[[T.Any], Effect[T.Any]], op: Union) -> Union:  #565 (line in Coconut source)
    _coconut_where_key_5, _coconut_where_operation_1 = func(op.weaving.weaveEffect).__operation__()  #567 (line in Coconut source)


    return Union(_coconut_where_key_5, 0, op.weaving._replace(weaveEffect=_coconut_where_operation_1))  #566 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_operation)  #565 (line in Coconut source)


@_coconut_tco  #570 (line in Coconut source)
def stateful(  #570 (line in Coconut source)
    effect: T.Any,  #571 (line in Coconut source)
    handler: _coconut.typing.Callable[[T.Any, T.Any], _Action],  #572 (line in Coconut source)
    state: T.Any,  #573 (line in Coconut source)
    m: _Action  #574 (line in Coconut source)
    ) -> Sem[T.Any]:  #575 (line in Coconut source)
    """
    stateful :: (forall x m. e m x -> s -> Sem r (s, x)) -> s -> Sem (e ': r) a -> Sem r (s, a)
    -- interprets an effect with a state, given a function from an operation
    --  and the state to the new state and the operation's result
    """  #580 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #581 (line in Coconut source)
        if TYPE_CHECKING:  #581 (line in Coconut source)
            before = weaving = _coconut.typing.cast(_coconut.typing.Any, None)  #581 (line in Coconut source)
        else:  #581 (line in Coconut source)
            try: before = _coconut_lambda_locals_0['before'] if 'before' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #581 (line in Coconut source)
            except _coconut.NameError: pass  #581 (line in Coconut source)
            try: weaving = _coconut_lambda_locals_0['weaving'] if 'weaving' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #581 (line in Coconut source)
            except _coconut.NameError: pass  #581 (line in Coconut source)
        if TYPE_CHECKING:  #581 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((after, weaving.finish(x))) for [after, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #583 (line in Coconut source)
        else:  #581 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #581 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #581 (line in Coconut source)
                if TYPE_CHECKING:  #581 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut.unmatched  #581 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #581 (line in Coconut source)
                    after = _coconut.unmatched  #583 (line in Coconut source)
                    x = _coconut.unmatched  #583 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #583 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #581 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #581 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((after, x))', _coconut_match_args, _coconut_match_kwargs)  #581 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #581 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 2)):  #581 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((after, x))', _coconut_match_args, _coconut_match_kwargs)  #581 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_temp_12[0]  #581 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12[1]  #581 (line in Coconut source)
                if _coconut_match_kwargs:  #581 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((after, x))', _coconut_match_args, _coconut_match_kwargs)  #581 (line in Coconut source)
                after = _coconut_match_set_name_after  #581 (line in Coconut source)
                x = _coconut_match_set_name_x  #581 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #581 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((after, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #581 (line in Coconut source)
                return (after, weaving.finish(x))  #583 (line in Coconut source)

        return _coconut_lambda_0  #581 (line in Coconut source)
    return _coconut_tail_call_of(statefulWeaving)(effect, lambda weaving, before: (  #581 (line in Coconut source)
        asSem(handler(weaving.weaveEffect, before)).__fmap__(  #582 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([((after, weaving.finish(x))) for [after, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: before, lambda: weaving, ))))))  #583 (line in Coconut source)
        , state, m)  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stateful)  #570 (line in Coconut source)


@_coconut_tco  #588 (line in Coconut source)
def statefulWeaving(  #588 (line in Coconut source)
    effect: T.Any,  #589 (line in Coconut source)
    handler: _coconut.typing.Callable[[Weaving, T.Any], _Action],  #590 (line in Coconut source)
    state: T.Any,  #591 (line in Coconut source)
    m: _Action  #592 (line in Coconut source)
    ) -> Sem[T.Any]:  #593 (line in Coconut source)
    """
    stateful, for operations with actions inside them: the function's result is
    the new state and weaveResult's.
    """  #597 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #598 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #598 (line in Coconut source)
        if TYPE_CHECKING:  #598 (line in Coconut source)
            _coconut_match_set_name_new = _coconut.unmatched  #598 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #598 (line in Coconut source)
            new = _coconut.unmatched  #598 (line in Coconut source)
            x = _coconut.unmatched  #598 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #598 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #598 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #598 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (_With(new, x))', _coconut_match_args, _coconut_match_kwargs)  #598 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_args[0]  #598 (line in Coconut source)
        if not (_coconut.isinstance(_coconut_match_temp_13, _With)):  #598 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (_With(new, x))', _coconut_match_args, _coconut_match_kwargs)  #598 (line in Coconut source)
        _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is _With and _coconut.len(_coconut_match_temp_13) == 2 else _coconut_match_data_fields(_coconut_match_temp_13, _With, '_With', 2)  #598 (line in Coconut source)
        if _coconut_match_temp_14 is None:  #598 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (_With(new, x))', _coconut_match_args, _coconut_match_kwargs)  #598 (line in Coconut source)
        _coconut_match_set_name_new = _coconut_match_temp_14[0]  #598 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_14[1]  #598 (line in Coconut source)
        if _coconut_match_kwargs:  #598 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (_With(new, x))', _coconut_match_args, _coconut_match_kwargs)  #598 (line in Coconut source)
        new = _coconut_match_set_name_new  #598 (line in Coconut source)
        x = _coconut_match_set_name_x  #598 (line in Coconut source)
        return (new, x)  #598 (line in Coconut source)

    return _coconut_tail_call_of(_stateful(keyOf(effect), handler, state, m).__fmap__)(_coconut_lambda_1)  #598 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statefulWeaving)  #588 (line in Coconut source)


@_coconut_tco  #601 (line in Coconut source)
def _stateful(  #601 (line in Coconut source)
    key: Key,  #602 (line in Coconut source)
    handler: _coconut.typing.Callable[[Weaving, T.Any], _Action],  #603 (line in Coconut source)
    state: T.Any,  #604 (line in Coconut source)
    m: _Action  #605 (line in Coconut source)
    ) -> Sem[T.Any]:  #606 (line in Coconut source)
    _coconut_where_go_1 = _coconut_partial(_stateful, key, handler)  #608 (line in Coconut source)

    @_coconut_tco  #610 (line in Coconut source)
    def _coconut_where_step_1(op: Union, rest: _coconut.typing.Callable[[T.Any], Sem[T.Any]]) -> Sem[T.Any]:  #610 (line in Coconut source)
        if isFor(key, op):  #611 (line in Coconut source)
            if TYPE_CHECKING:  #612 (line in Coconut source)
                _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(_coconut_where_go_1(new, rest(x))) for [new, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #613 (line in Coconut source)
            else:  #612 (line in Coconut source)
                @_coconut_tco  #612 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #612 (line in Coconut source)
                def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #612 (line in Coconut source)
                    if TYPE_CHECKING:  #612 (line in Coconut source)
                        _coconut_match_set_name_new = _coconut.unmatched  #612 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut.unmatched  #612 (line in Coconut source)
                        new = _coconut.unmatched  #613 (line in Coconut source)
                        x = _coconut.unmatched  #613 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #613 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #612 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #612 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((new, x))', _coconut_match_args, _coconut_match_kwargs)  #612 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #612 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 2)):  #612 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((new, x))', _coconut_match_args, _coconut_match_kwargs)  #612 (line in Coconut source)
                    _coconut_match_set_name_new = _coconut_match_temp_15[0]  #612 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15[1]  #612 (line in Coconut source)
                    if _coconut_match_kwargs:  #612 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((new, x))', _coconut_match_args, _coconut_match_kwargs)  #612 (line in Coconut source)
                    new = _coconut_match_set_name_new  #612 (line in Coconut source)
                    x = _coconut_match_set_name_x  #612 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #612 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((new, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #612 (line in Coconut source)
                    return _coconut_tail_call_of(_coconut_where_go_1)(new, rest(x))  #613 (line in Coconut source)

            return _coconut_tail_call_of(asSem(handler(op.weaving, state)).__bind__)(  #612 (line in Coconut source)
                ((lambda _coconut_lambda_arg_0: ([(_coconut_where_go_1(new, rest(x))) for [new, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))  #613 (line in Coconut source)
        @_coconut_tco  #615 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #615 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #615 (line in Coconut source)
            if TYPE_CHECKING:  #615 (line in Coconut source)
                _coconut_match_set_name_new = _coconut.unmatched  #615 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut.unmatched  #615 (line in Coconut source)
                new = _coconut.unmatched  #617 (line in Coconut source)
                inner = _coconut.unmatched  #617 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #617 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #615 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #615 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (_With(new, inner))', _coconut_match_args, _coconut_match_kwargs)  #615 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_args[0]  #615 (line in Coconut source)
            if not (_coconut.isinstance(_coconut_match_temp_16, _With)):  #615 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (_With(new, inner))', _coconut_match_args, _coconut_match_kwargs)  #615 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is _With and _coconut.len(_coconut_match_temp_16) == 2 else _coconut_match_data_fields(_coconut_match_temp_16, _With, '_With', 2)  #615 (line in Coconut source)
            if _coconut_match_temp_17 is None:  #615 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (_With(new, inner))', _coconut_match_args, _coconut_match_kwargs)  #615 (line in Coconut source)
            _coconut_match_set_name_new = _coconut_match_temp_17[0]  #615 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_match_temp_17[1]  #615 (line in Coconut source)
            if _coconut_match_kwargs:  #615 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (_With(new, inner))', _coconut_match_args, _coconut_match_kwargs)  #615 (line in Coconut source)
            new = _coconut_match_set_name_new  #615 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #615 (line in Coconut source)
            return _coconut_tail_call_of(_coconut_where_go_1)(new, inner)  #617 (line in Coconut source)

        @_coconut_tco  #615 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #615 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #615 (line in Coconut source)
            if TYPE_CHECKING:  #615 (line in Coconut source)
                _coconut_match_set_name_new = _coconut.unmatched  #615 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #615 (line in Coconut source)
                new = _coconut.unmatched  #620 (line in Coconut source)
                x = _coconut.unmatched  #620 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #620 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #615 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #615 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (_With(new, x))', _coconut_match_args, _coconut_match_kwargs)  #615 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_args[0]  #615 (line in Coconut source)
            if not (_coconut.isinstance(_coconut_match_temp_18, _With)):  #615 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (_With(new, x))', _coconut_match_args, _coconut_match_kwargs)  #615 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is _With and _coconut.len(_coconut_match_temp_18) == 2 else _coconut_match_data_fields(_coconut_match_temp_18, _With, '_With', 2)  #615 (line in Coconut source)
            if _coconut_match_temp_19 is None:  #615 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (_With(new, x))', _coconut_match_args, _coconut_match_kwargs)  #615 (line in Coconut source)
            _coconut_match_set_name_new = _coconut_match_temp_19[0]  #615 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_19[1]  #615 (line in Coconut source)
            if _coconut_match_kwargs:  #615 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (_With(new, x))', _coconut_match_args, _coconut_match_kwargs)  #615 (line in Coconut source)
            new = _coconut_match_set_name_new  #615 (line in Coconut source)
            x = _coconut_match_set_name_x  #615 (line in Coconut source)
            return _coconut_tail_call_of(_coconut_where_go_1)(new, rest(x))  #620 (line in Coconut source)

        return _coconut_tail_call_of(forward(weave(  #615 (line in Coconut source)
            _With(state, ()),  #616 (line in Coconut source)
            (_coconut_lambda_3),  #617 (line in Coconut source)
            lambda xs: Just(xs.value),  #618 (line in Coconut source)
            past(key, op)  #619 (line in Coconut source)
            )).__bind__)(_coconut_lambda_4)  #620 (line in Coconut source)


    # Interpreting operations that have actions inside them:


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_step_1, None, lambda: {"Union": lambda: Union, "_coconut": lambda: _coconut, "T": lambda: T, "Sem": lambda: Sem})  #610 (line in Coconut source)


    return _coconut_tail_call_of(stepping)(lambda x: Sem.__pure__(_With(state, x)), _coconut_where_step_1, m)  #607 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stateful)  #601 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #626 (line in Coconut source)
class Tactics(Effect[_coconut_typevar_A_5], _coconut.typing.Generic[_coconut_typevar_A_5]):  #626 (line in Coconut source)
    """
    data Tactics f n r m a
    -- what a handler of such operations can do with their actions
    """  #630 (line in Coconut source)


class GetInitialState(_coconut.collections.namedtuple("GetInitialState", ()), Tactics[T.Any]):  #633 (line in Coconut source)
    """GetInitialState :: Tactics f n r m (f ())"""  #634 (line in Coconut source)


    __slots__ = ()  #633 (line in Coconut source)
    _coconut_is_data = True  #633 (line in Coconut source)
    __match_args__ = ()  #633 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #633 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #633 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #633 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #633 (line in Coconut source)
    def __eq__(self, other):  #633 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #633 (line in Coconut source)
    def __hash__(self):  #633 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #633 (line in Coconut source)
    if not TYPE_CHECKING:  #633 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #633 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #633 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #633 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #633 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #633 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #633 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #633 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #633 (line in Coconut source)
        __iter_getitem__ = None  #633 (line in Coconut source)

class HoistInterpretation(_coconut.NamedTuple("HoistInterpretation", [("func", '_coconut.typing.Callable[[T.Any], _Action]')]), Tactics[T.Any]):  #637 (line in Coconut source)
    """HoistInterpretation :: (a -> n b) -> Tactics f n r m (f a -> Sem r (f b))"""  #638 (line in Coconut source)


    __slots__ = ()  #637 (line in Coconut source)
    _coconut_is_data = True  #637 (line in Coconut source)
    __match_args__ = ('func',)  #637 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #637 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #637 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #637 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #637 (line in Coconut source)
    def __eq__(self, other):  #637 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #637 (line in Coconut source)
    def __hash__(self):  #637 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #637 (line in Coconut source)
    if not TYPE_CHECKING:  #637 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], _Action]  #637 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #637 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #637 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #637 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #637 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #637 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #637 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #637 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #637 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #637 (line in Coconut source)
        __iter_getitem__ = None  #637 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #637 (line in Coconut source)

class HoistInterpretationH(_coconut.NamedTuple("HoistInterpretationH", [("func", '_coconut.typing.Callable[[T.Any], _Action]'), ("state", 'T.Any')]), Tactics[T.Any]):  #641 (line in Coconut source)
    """HoistInterpretationH :: (a -> n b) -> f a -> Tactics f n r m (f b)"""  #642 (line in Coconut source)


    __slots__ = ()  #641 (line in Coconut source)
    _coconut_is_data = True  #641 (line in Coconut source)
    __match_args__ = ('func', 'state')  #641 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #641 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #641 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #641 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #641 (line in Coconut source)
    def __eq__(self, other):  #641 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #641 (line in Coconut source)
    def __hash__(self):  #641 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #641 (line in Coconut source)
    if not TYPE_CHECKING:  #641 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], _Action]  #641 (line in Coconut source)
        state: T.Any  #641 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #641 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #641 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #641 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #641 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #641 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, state,) = _coconut.data_field_getters(2)  #641 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #641 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #641 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #641 (line in Coconut source)
        __iter_getitem__ = None  #641 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'state'))  #641 (line in Coconut source)

class Inspector(_coconut.NamedTuple("Inspector", [("inspect", '_coconut.typing.Callable[[T.Any], Maybe[T.Any]]')])):  #645 (line in Coconut source)
    """
    newtype Inspector f = Inspector { inspect :: forall x. f x -> Maybe x }
    -- looks at a result inside of the interpreters' state, if there is one
    """  #649 (line in Coconut source)


    __slots__ = ()  #645 (line in Coconut source)
    _coconut_is_data = True  #645 (line in Coconut source)
    __match_args__ = ('inspect',)  #645 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #645 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #645 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #645 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #645 (line in Coconut source)
    def __eq__(self, other):  #645 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #645 (line in Coconut source)
    def __hash__(self):  #645 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #645 (line in Coconut source)
    if not TYPE_CHECKING:  #645 (line in Coconut source)
        inspect: _coconut.typing.Callable[[T.Any], Maybe[T.Any]]  #645 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #645 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #645 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #645 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #645 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #645 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inspect,) = _coconut.data_field_getters(1)  #645 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #645 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inspect',))  #645 (line in Coconut source)

class GetInspector(_coconut.collections.namedtuple("GetInspector", ()), Tactics[Inspector]):  #652 (line in Coconut source)
    """GetInspector :: Tactics f n r m (Inspector f)"""  #653 (line in Coconut source)


    #: getInitialStateT :: Sem (WithTactics e f m r) (f ())
    __slots__ = ()  #652 (line in Coconut source)
    _coconut_is_data = True  #652 (line in Coconut source)
    __match_args__ = ()  #652 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #652 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #652 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #652 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #652 (line in Coconut source)
    def __eq__(self, other):  #652 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #652 (line in Coconut source)
    def __hash__(self):  #652 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #652 (line in Coconut source)
    if not TYPE_CHECKING:  #652 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #652 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #652 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #652 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #652 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #652 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #652 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #652 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #652 (line in Coconut source)
        __iter_getitem__ = None  #652 (line in Coconut source)

getInitialStateT: Sem[T.Any] = send(GetInitialState())  #657 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #657 (line in Coconut source)

#: getInspectorT :: Sem (WithTactics e f m r) (Inspector f)
getInspectorT: Sem[Inspector] = send(GetInspector())  #660 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #660 (line in Coconut source)


@_coconut_tco  #663 (line in Coconut source)
def pureT(x: T.Any) -> Sem[T.Any]:  #663 (line in Coconut source)
    """
    pureT :: Functor f => a -> Sem (WithTactics e f m r) (f a)
    -- an operation's result
    """  #667 (line in Coconut source)
    return _coconut_tail_call_of(getInitialStateT.__fmap__)(lambda state: fill(state, x))  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pureT)  #663 (line in Coconut source)


@_coconut_tco  #671 (line in Coconut source)
def bindT(func: _coconut.typing.Callable[[T.Any], _Action]) -> Sem[_coconut.typing.Callable[[T.Any], Sem[T.Any]]]:  #671 (line in Coconut source)
    """
    bindT :: (a -> m b) -> Sem (WithTactics e f m r) (f a -> Sem (e ': r) (f b))
    -- a function from inside an operation as one that a handler can use, whose
    --  actions still have to be interpreted
    """  #676 (line in Coconut source)
    return _coconut_tail_call_of(send)(HoistInterpretation(func))  #677 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindT)  #671 (line in Coconut source)


@_coconut_tco  #680 (line in Coconut source)
def runT(m: _Action) -> Sem[Sem[T.Any]]:  #680 (line in Coconut source)
    """
    runT :: m a -> Sem (WithTactics e f m r) (Sem (e ': r) (f a))
    -- an action from inside an operation as one that a handler can use, which
    --  still has to be interpreted
    """  #685 (line in Coconut source)
    return _coconut_tail_call_of(getInitialStateT.__bind__)(lambda state: bindT(lambda _: m).__fmap__(lambda func: func(state)))  #686 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runT)  #680 (line in Coconut source)


@_coconut_tco  #689 (line in Coconut source)
def bindTSimple(func: _coconut.typing.Callable[[T.Any], _Action], state: T.Any) -> Sem[T.Any]:  #689 (line in Coconut source)
    """
    bindTSimple :: (a -> m b) -> f a -> Sem (WithTactics e f m r) (f b)
    -- like bindT, but runs the action, with the same interpreter
    """  #693 (line in Coconut source)
    return _coconut_tail_call_of(send)(HoistInterpretationH(func, state))  #694 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindTSimple)  #689 (line in Coconut source)


@_coconut_tco  #697 (line in Coconut source)
def runTSimple(m: _Action) -> Sem[T.Any]:  #697 (line in Coconut source)
    """
    runTSimple :: m a -> Tactical e m r a
    -- runs an action from inside an operation, with the same interpreter
    """  #701 (line in Coconut source)
    return _coconut_tail_call_of(getInitialStateT.__bind__)(_coconut_lambda_partial(bindTSimple, lambda _: m))  #702 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTSimple)  #697 (line in Coconut source)


@_coconut_tco  #705 (line in Coconut source)
def liftT(m: _Action) -> Sem[T.Any]:  #705 (line in Coconut source)
    """
    liftT :: Functor f => Sem r a -> Sem (WithTactics e f m r) (f a)
    -- an action whose result is the operation's
    """  #709 (line in Coconut source)
    return _coconut_tail_call_of(raise_(Tactics, m).__bind__)(pureT)  #710 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftT)  #705 (line in Coconut source)


@_coconut_tco  #713 (line in Coconut source)
def _tactics(  #713 (line in Coconut source)
    op: Weaving,  #714 (line in Coconut source)
    inside: _Interpreter,  #715 (line in Coconut source)
    again: _Interpreter,  #716 (line in Coconut source)
    m: _Action  #717 (line in Coconut source)
    ) -> Sem[T.Any]:  #718 (line in Coconut source)
    """
    A handler's program, with an operation's actions run by weaveDistrib, and then
    inside (for bindT, whose actions the handler then interprets), or again (for
    bindTSimple). The actions are raised, since the only Tactics they could have
    are the ones of a handler that this one is a part of.
    """  #724 (line in Coconut source)
    _coconut_where_state_0, _coconut_where_distrib_0 = op.weaveState, op.weaveDistrib  #726 (line in Coconut source)

    if TYPE_CHECKING:  #728 (line in Coconut source)
        @_coconut_tco  #728 (line in Coconut source)
        def _coconut_where_answer_0(tactic: _coconut.typing.Union[GetInitialState, GetInspector, HoistInterpretation, HoistInterpretationH]) -> Sem[T.Any]:  #728 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #728 (line in Coconut source)
                if _coconut.isinstance(tactic, GetInitialState) or _coconut.isinstance(tactic, GetInspector) or _coconut.isinstance(tactic, HoistInterpretation) or _coconut.isinstance(tactic, HoistInterpretationH):  #728 (line in Coconut source)
                    pass  #728 (line in Coconut source)
                else:  #728 (line in Coconut source)
                    _coconut.match_must_be_total(tactic)  #728 (line in Coconut source)
            if _coconut.isinstance(tactic, GetInitialState):  #732 (line in Coconut source)
                return Sem.__pure__(_coconut_where_state_0)  #732 (line in Coconut source)
            if _coconut.isinstance(tactic, GetInspector):  #733 (line in Coconut source)
                return Sem.__pure__(Inspector(op.weaveInspect))  #733 (line in Coconut source)
            if _coconut.isinstance(tactic, HoistInterpretation):  #734 (line in Coconut source)
                _coconut_case_func_0 = tactic.func  #734 (line in Coconut source)
                return Sem.__pure__(  #734 (line in Coconut source)
                    lambda x: raise_(Tactics, inside(_coconut_where_distrib_0(fmap(_coconut_case_func_0, x)))))  #735 (line in Coconut source)
            if _coconut.isinstance(tactic, HoistInterpretationH):  #737 (line in Coconut source)
                _coconut_case_func_1 = tactic.func  #737 (line in Coconut source)
                _coconut_case_x_0 = tactic.state  #737 (line in Coconut source)
                return again(_coconut_where_distrib_0(fmap(_coconut_case_func_1, _coconut_case_x_0)))  #737 (line in Coconut source)

            raise _coconut.NotImplementedError  #728 (line in Coconut source)
    else:  #728 (line in Coconut source)
        @_coconut_tco  #728 (line in Coconut source)
        @_coconut_match_params('1 tactic', {"tactic": '_coconut.typing.Union[GetInitialState, GetInspector, HoistInterpretation, HoistInterpretationH]', "return": 'Sem[T.Any]'}, closure={"_coconut": lambda: _coconut, "GetInitialState": lambda: GetInitialState, "GetInspector": lambda: GetInspector, "HoistInterpretation": lambda: HoistInterpretation, "HoistInterpretationH": lambda: HoistInterpretationH, "Sem": lambda: Sem, "T": lambda: T})  #728 (line in Coconut source)
        def _coconut_where_answer_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #728 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #728 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #728 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #728 (line in Coconut source)
            if not _coconut_match_check_1:  #732 (line in Coconut source)
                if _coconut_match_args_len == 1:  #732 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #732 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, GetInitialState):  #732 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_20, GetInitialState, 'GetInitialState', 0)  #732 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #732 (line in Coconut source)
                            if not _coconut_match_kwargs:  #732 (line in Coconut source)
                                _coconut_match_check_1 = True  #732 (line in Coconut source)
                if _coconut_match_check_1:  #732 (line in Coconut source)

                    return _coconut_tail_call_of(Sem.__pure__)(_coconut_where_state_0)  #732 (line in Coconut source)

            if not _coconut_match_check_1:  #733 (line in Coconut source)
                if _coconut_match_args_len == 1:  #733 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #733 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, GetInspector):  #733 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_22, GetInspector, 'GetInspector', 0)  #733 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #733 (line in Coconut source)
                            if not _coconut_match_kwargs:  #733 (line in Coconut source)
                                _coconut_match_check_1 = True  #733 (line in Coconut source)
                if _coconut_match_check_1:  #733 (line in Coconut source)

                    return _coconut_tail_call_of(Sem.__pure__)(Inspector(op.weaveInspect))  #733 (line in Coconut source)

            if not _coconut_match_check_1:  #734 (line in Coconut source)
                if _coconut_match_args_len == 1:  #734 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #734 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, HoistInterpretation):  #734 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_match_temp_24, HoistInterpretation, 'HoistInterpretation', 1)  #734 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #734 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_25[0]  #734 (line in Coconut source)
                            if not _coconut_match_kwargs:  #734 (line in Coconut source)
                                _coconut_match_check_1 = True  #734 (line in Coconut source)
                if _coconut_match_check_1:  #734 (line in Coconut source)
                    func = _coconut_match_set_name_func  #734 (line in Coconut source)

                    return _coconut_tail_call_of(Sem.__pure__)(  #734 (line in Coconut source)
                        lambda x: raise_(Tactics, inside(_coconut_where_distrib_0(fmap(func, x)))))  #735 (line in Coconut source)

            if not _coconut_match_check_1:  #737 (line in Coconut source)
                if _coconut_match_args_len == 1:  #737 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #737 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, HoistInterpretationH):  #737 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_match_temp_26, HoistInterpretationH, 'HoistInterpretationH', 2)  #737 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #737 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_27[0]  #737 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_27[1]  #737 (line in Coconut source)
                            if not _coconut_match_kwargs:  #737 (line in Coconut source)
                                _coconut_match_check_1 = True  #737 (line in Coconut source)
                if _coconut_match_check_1:  #737 (line in Coconut source)
                    func = _coconut_match_set_name_func  #737 (line in Coconut source)
                    x = _coconut_match_set_name_x  #737 (line in Coconut source)

                    return _coconut_tail_call_of(again)(_coconut_where_distrib_0(fmap(func, x)))  #737 (line in Coconut source)


            if _coconut_match_check_1 is False:  #728 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def answer', _coconut_match_args, _coconut_match_kwargs)  #728 (line in Coconut source)




    _coconut_where_own_0 = lambda tactic: _coconut_where_answer_0(tactic.weaveEffect).__fmap__(tactic.finish)  #739 (line in Coconut source)


    return _coconut_tail_call_of(interpretWeaving(Tactics, _coconut_where_own_0, m).__fmap__)(op.weaveResult)  #725 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tactics)  #713 (line in Coconut source)


@_coconut_tco  #742 (line in Coconut source)
def interpretH(effect: T.Any, handler: _coconut.typing.Callable[[T.Any], _Action], m: _Action) -> Sem[T.Any]:  #742 (line in Coconut source)
    """
    interpretH :: (forall rInitial x. e (Sem rInitial) x -> Tactical e (Sem rInitial) r x) -> Sem (e ': r) a -> Sem r a
    -- interpret, for operations with actions inside them. The handler's result
    --  has to come from pureT, runTSimple, bindTSimple, or the actions of runT
    --  and bindT, since it has the other interpreters' states inside it:

        case def handler:
            type(op: Ask | Local) -> Sem[T.Any]
            case(Ask()) = pureT(value)
            case(Local(func, m)) = runT(m) `bind` runReader$(func(value))
    """  #753 (line in Coconut source)
    return _coconut_tail_call_of(interpretWeaving)(  #754 (line in Coconut source)
        effect,  #755 (line in Coconut source)
        lambda op: _tactics(op, ident, _coconut_partial(interpretH, effect, handler), handler(op.weaveEffect)),  #756 (line in Coconut source)
        m)  #757 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpretH)  #742 (line in Coconut source)


@_coconut_tco  #761 (line in Coconut source)
def reinterpretH(  #761 (line in Coconut source)
    effect: T.Any,  #762 (line in Coconut source)
    into: T.Any,  #763 (line in Coconut source)
    handler: _coconut.typing.Callable[[T.Any], _Action],  #764 (line in Coconut source)
    m: _Action  #765 (line in Coconut source)
    ) -> Sem[T.Any]:  #766 (line in Coconut source)
    """
    reinterpretH :: (forall rInitial x. e1 (Sem rInitial) x -> Tactical e1 (Sem rInitial) (e2 ': r) x) -> Sem (e1 ': r) a -> Sem (e2 ': r) a
    """  #769 (line in Coconut source)
    _coconut_where_key_6 = keyOf(effect)  #781 (line in Coconut source)
    _coconut_where_keys_0 = keysOf(into)  #782 (line in Coconut source)


    return _coconut_tail_call_of(interpreting)(  #770 (line in Coconut source)
        _coconut_where_key_6, lambda op: _tactics(  #772 (line in Coconut source)
            op,  #773 (line in Coconut source)
            _coconut_lambda_partial(hoistSem, lambda inner: inner if isFor(_coconut_where_key_6, inner) else raised(_coconut_where_keys_0, inner)),  #774 (line in Coconut source)
            _coconut_partial(reinterpretH, effect, into, handler),  #775 (line in Coconut source)
            handler(op.weaveEffect)),  #776 (line in Coconut source)
        _coconut_base_compose(_coconut_partial(past, _coconut_where_key_6), (_coconut_partial(raised, _coconut_where_keys_0), 0, False)),  #778 (line in Coconut source)
        m)  #779 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(reinterpretH)  #761 (line in Coconut source)


@_coconut_tco  #785 (line in Coconut source)
def interceptH(effect: T.Any, handler: _coconut.typing.Callable[[T.Any], _Action], m: _Action) -> Sem[T.Any]:  #785 (line in Coconut source)
    """
    interceptH :: Member e r => (forall x rInitial. e (Sem rInitial) x -> Tactical e (Sem rInitial) r x) -> Sem r a -> Sem r a
    """  #788 (line in Coconut source)
    return _coconut_tail_call_of(interpreting)(  #789 (line in Coconut source)
        keyOf(effect),  #790 (line in Coconut source)
        lambda op: _tactics(  #791 (line in Coconut source)
            op,  #792 (line in Coconut source)
            _coconut_partial(raise_, effect),  #793 (line in Coconut source)
            _coconut_partial(interceptH, effect, handler),  #794 (line in Coconut source)
            handler(op.weaveEffect)),  #795 (line in Coconut source)
        ident,  #797 (line in Coconut source)
        m)  #798 (line in Coconut source)


# Running:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interceptH)  #785 (line in Coconut source)


@_coconut_tco  #805 (line in Coconut source)
def _unhandled(op: Union) -> T.NoReturn:  #805 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #805 (line in Coconut source)
        f"Polysemy: nothing interprets {nameOf(op.key)}"  #806 (line in Coconut source)
        + (" (after it was raised)" if op.skip else ""))  #807 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unhandled)  #805 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #811 (line in Coconut source)

@_coconut_tco  #815 (line in Coconut source)
def run(m: Action[_coconut_typevar_A_6]) -> _coconut_typevar_A_6:  #811 (line in Coconut source)
    """
    run :: Sem '[] a -> a
    -- a program's result, once each of its effects has been interpreted
    """  #815 (line in Coconut source)
    _coconut_case_match_to_2 = _view(asSem(m), None)  #816 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #817 (line in Coconut source)
    if TYPE_CHECKING:  #817 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #817 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #817 (line in Coconut source)
        x = _coconut.unmatched  #817 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, _Done):  #817 (line in Coconut source)
        _coconut_match_temp_28 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Done and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _Done, '_Done', 1)  #817 (line in Coconut source)
        if _coconut_match_temp_28 is not None:  #817 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_28[0]  #817 (line in Coconut source)
            _coconut_case_match_check_2 = True  #817 (line in Coconut source)
    if _coconut_case_match_check_2:  #817 (line in Coconut source)
        x = _coconut_match_set_name_x  #817 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #817 (line in Coconut source)
        return x  #818 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #819 (line in Coconut source)
        if TYPE_CHECKING:  #819 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #819 (line in Coconut source)
            _coconut_match_set_name_op = _coconut.unmatched  #819 (line in Coconut source)
            op = _coconut.unmatched  #819 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Operation):  #819 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Operation and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _Operation, '_Operation', 2)  #819 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #819 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_29[0]  #819 (line in Coconut source)
                _coconut_case_match_check_2 = True  #819 (line in Coconut source)
        if _coconut_case_match_check_2:  #819 (line in Coconut source)
            op = _coconut_match_set_name_op  #819 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #819 (line in Coconut source)
            return _coconut_tail_call_of(_unhandled)(op)  #820 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #816 (line in Coconut source)
        if TYPE_CHECKING:  #816 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #816 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Done) or _coconut.isinstance(_coconut_case_match_to_2, _Operation):  #816 (line in Coconut source)
                _coconut.match_already_handled()  #816 (line in Coconut source)
            else:  #816 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #816 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #816 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #811 (line in Coconut source)


@_coconut_tco  #823 (line in Coconut source)
def running(  #823 (line in Coconut source)
    effect: type,  #824 (line in Coconut source)
    perform: _coconut.typing.Callable[[Weaving, _Interpreter], T.Any],  #825 (line in Coconut source)
    m: _Action  #826 (line in Coconut source)
    ) -> T.Any:  #827 (line in Coconut source)
    """A program with only one effect left, whose operations are actions of a monad."""  #828 (line in Coconut source)
    _coconut_case_match_to_3 = _view(asSem(m), None)  #829 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #830 (line in Coconut source)
    if TYPE_CHECKING:  #830 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #830 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #830 (line in Coconut source)
        x = _coconut.unmatched  #830 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, _Done):  #830 (line in Coconut source)
        _coconut_match_temp_30 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Done and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _Done, '_Done', 1)  #830 (line in Coconut source)
        if _coconut_match_temp_30 is not None:  #830 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_30[0]  #830 (line in Coconut source)
            _coconut_case_match_check_3 = True  #830 (line in Coconut source)
    if _coconut_case_match_check_3:  #830 (line in Coconut source)
        x = _coconut_match_set_name_x  #830 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #830 (line in Coconut source)
        return _coconut_tail_call_of(pure)(x)  #831 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #832 (line in Coconut source)
        if TYPE_CHECKING:  #832 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #832 (line in Coconut source)
            _coconut_match_set_name_op = _coconut.unmatched  #832 (line in Coconut source)
            _coconut_match_set_name_frames = _coconut.unmatched  #832 (line in Coconut source)
            op = _coconut.unmatched  #832 (line in Coconut source)
            frames = _coconut.unmatched  #832 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _Operation):  #832 (line in Coconut source)
            _coconut_match_temp_31 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Operation and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _Operation, '_Operation', 2)  #832 (line in Coconut source)
            if _coconut_match_temp_31 is not None:  #832 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_31[0]  #832 (line in Coconut source)
                _coconut_match_set_name_frames = _coconut_match_temp_31[1]  #832 (line in Coconut source)
                _coconut_case_match_check_3 = True  #832 (line in Coconut source)
        if _coconut_case_match_check_3:  #832 (line in Coconut source)
            op = _coconut_match_set_name_op  #832 (line in Coconut source)
            frames = _coconut_match_set_name_frames  #832 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #832 (line in Coconut source)
            if isFor(effect, op):  #841 (line in Coconut source)
                return _coconut_tail_call_of((bind))(perform(op.weaving, _coconut_partial(running, effect, perform)),  #833 (line in Coconut source)
                    (lambda x: running(  #834 (line in Coconut source)
                        effect,  #835 (line in Coconut source)
                        perform,  #836 (line in Coconut source)
                        Sem.__pure__(x) if frames is None else Sem(  #837 (line in Coconut source)
                            _Then(Sem.__pure__(x), frames)))))  #838 (line in Coconut source)
            return _coconut_tail_call_of(_unhandled)(op)  #841 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #829 (line in Coconut source)
        if TYPE_CHECKING:  #829 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #829 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Done) or _coconut.isinstance(_coconut_case_match_to_3, _Operation):  #829 (line in Coconut source)
                _coconut.match_already_handled()  #829 (line in Coconut source)
            else:  #829 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #829 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #829 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(running)  #823 (line in Coconut source)


@_coconut_tco  #844 (line in Coconut source)
def runM(m: Action[T.Any]) -> T.Any:  #844 (line in Coconut source)
    """
    runM :: Monad m => Sem '[Embed m] a -> m a
    -- a program with only embed (or liftIO) left, as an action, such as an IO
    """  #848 (line in Coconut source)
    return _coconut_tail_call_of(running)(Embed, lambda op, _: (fmap)(op.finish, op.weaveEffect.unEmbed), m)  #849 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runM)  #844 (line in Coconut source)


__all__ = [  #852 (line in Coconut source)
    "Key",  #853 (line in Coconut source)
    "fill",  #854 (line in Coconut source)
    "Weaving",  #855 (line in Coconut source)
    "Union",  #856 (line in Coconut source)
    "weave",  #857 (line in Coconut source)
    "Sem",  #858 (line in Coconut source)
    "Effect",  #859 (line in Coconut source)
    "Action",  #860 (line in Coconut source)
    "effectOf",  #861 (line in Coconut source)
    "keyOf",  #862 (line in Coconut source)
    "nameOf",  #863 (line in Coconut source)
    "send",  #864 (line in Coconut source)
    "asSem",  #865 (line in Coconut source)
    "Embed",  #866 (line in Coconut source)
    "embed",  #867 (line in Coconut source)
    "stepping",  #868 (line in Coconut source)
    "forward",  #869 (line in Coconut source)
    "isFor",  #870 (line in Coconut source)
    "past",  #871 (line in Coconut source)
    "raised",  #872 (line in Coconut source)
    "hoist",  #873 (line in Coconut source)
    "interpreting",  #874 (line in Coconut source)
    "hoistSem",  #875 (line in Coconut source)
    "raise_",  #876 (line in Coconut source)
    "raiseUnder",  #877 (line in Coconut source)
    "subsume",  #878 (line in Coconut source)
    "interpretWeaving",  #879 (line in Coconut source)
    "interpret",  #880 (line in Coconut source)
    "reinterpret",  #881 (line in Coconut source)
    "keysOf",  #882 (line in Coconut source)
    "intercept",  #883 (line in Coconut source)
    "rewrite",  #884 (line in Coconut source)
    "transform",  #885 (line in Coconut source)
    "rekeyed",  #886 (line in Coconut source)
    "stateful",  #887 (line in Coconut source)
    "statefulWeaving",  #888 (line in Coconut source)
    "Tactics",  #889 (line in Coconut source)
    "GetInitialState",  #890 (line in Coconut source)
    "HoistInterpretation",  #891 (line in Coconut source)
    "HoistInterpretationH",  #892 (line in Coconut source)
    "GetInspector",  #893 (line in Coconut source)
    "Inspector",  #894 (line in Coconut source)
    "getInitialStateT",  #895 (line in Coconut source)
    "getInspectorT",  #896 (line in Coconut source)
    "pureT",  #897 (line in Coconut source)
    "bindT",  #898 (line in Coconut source)
    "runT",  #899 (line in Coconut source)
    "bindTSimple",  #900 (line in Coconut source)
    "runTSimple",  #901 (line in Coconut source)
    "liftT",  #902 (line in Coconut source)
    "interpretH",  #903 (line in Coconut source)
    "reinterpretH",  #904 (line in Coconut source)
    "interceptH",  #905 (line in Coconut source)
    "run",  #906 (line in Coconut source)
    "running",  #907 (line in Coconut source)
    "runM"]  #908 (line in Coconut source)
