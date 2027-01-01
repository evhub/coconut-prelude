#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc5ca456b

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Control/Lens/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Lens.Internal: what optics are made of.

An optic is a function k => (s => f t): given k, a function from a focus
to a value in some Functor (an Applicative, for a traversal), it rebuilds
the whole structure in that functor. What an optic does is up to the
functor: Identity updates the foci, Const gets one, Foci collects them all
(lazily), and State replaces them one by one.

k can also be a Profunctor other than a function: Indexed is a function
that takes the focus's index too, and the ones that isos and prisms use
(Tagged, Exchange, and Market) let them be turned around.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.instances import defines  #17 (line in Coconut source)
from prelude.base.instances import method  #17 (line in Coconut source)
from prelude.base.instances import instance  #17 (line in Coconut source)
from prelude.base.classes import fmap  #18 (line in Coconut source)
from prelude.base.classes import asTypeOf  #18 (line in Coconut source)
from prelude.base.classes import mempty  #18 (line in Coconut source)
from prelude.base.classes import pure  #18 (line in Coconut source)
from prelude.base.classes import pure_as  #18 (line in Coconut source)
from prelude.base.classes import Polymorphic  #18 (line in Coconut source)
from prelude.base.classes import Pure  #18 (line in Coconut source)
from prelude.base.types import Either  #27 (line in Coconut source)
from prelude.base.types import Left  #27 (line in Coconut source)
from prelude.base.types import Right  #27 (line in Coconut source)
from prelude.base.types import either  #27 (line in Coconut source)
from prelude.base.foldable import traverse  #28 (line in Coconut source)
from prelude.base.newtype import Wrapper  #29 (line in Coconut source)
from prelude.Control.Lens.Type import Optic  #30 (line in Coconut source)
from prelude.Control.Monad.State import state  #31 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #31 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #32 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #33 (line in Coconut source)


# Functors:


def run_identity(x: T.Any) -> T.Any:  #39 (line in Coconut source)
    return ((asTypeOf)(x, Identity(None))).runIdentity  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run_identity)  #39 (line in Coconut source)


class _coconut_union_Foci(_coconut.union_base):  #43 (line in Coconut source)
    """
    The foci of a fold, as a lazy tree: an Applicative that only collects
    what it's given, so that a fold can stop early, or never end.
    """  #47 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    if TYPE_CHECKING:  #43 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoFoci], _coconut.typing.Type[Focus], _coconut.typing.Type[Both], _coconut.typing.Type[Lazily], _coconut.typing.Type[Remaining]], ...]]'  #43 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Foci]]'  #43 (line in Coconut source)
    else:  #43 (line in Coconut source)
        _coconut_union_variants = ('NoFoci', 'Focus', 'Both', 'Lazily', 'Remaining')  #43 (line in Coconut source)

    def __fmap__(self: Foci, func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)
        return self  #54 (line in Coconut source)


    def __contramap__(self: Foci, func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #56 (line in Coconut source)
        return self  #56 (line in Coconut source)


    @staticmethod  #58 (line in Coconut source)
    def __pure__(x: T.Any) -> T.Any:  #59 (line in Coconut source)
        return NoFoci()  #59 (line in Coconut source)


    def __ap__(self: Foci, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #61 (line in Coconut source)
        return Both(self, other)  #61 (line in Coconut source)


    def __mappend__(self: Foci, other: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #63 (line in Coconut source)
        return Both(self, other)  #63 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    def __mempty__() -> T.Any:  #66 (line in Coconut source)
        return NoFoci()  #66 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #43 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Foci = _coconut.class_named(_coconut_py_str('Foci'))(_coconut_union_Foci)  #43 (line in Coconut source)
class NoFoci(_coconut_union_Foci, _coconut.collections.namedtuple("NoFoci", ()), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ()  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)

class Focus(_coconut_union_Foci, _coconut.NamedTuple("Focus", [("x", 'T.Any')]), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('x',)  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        x: T.Any  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #49 (line in Coconut source)
class Both(_coconut_union_Foci, _coconut.NamedTuple("Both", [("left", 'T.Any'), ("right", 'T.Any')]), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('left', 'right')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        left: T.Any  #50 (line in Coconut source)
        right: T.Any  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #50 (line in Coconut source)
class Lazily(_coconut_union_Foci, _coconut.NamedTuple("Lazily", [("trees", '_coconut.typing.Iterable[T.Any]')]), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('trees',)  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        trees: _coconut.typing.Iterable[T.Any]  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (trees,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('trees',))  #51 (line in Coconut source)
class Remaining(_coconut_union_Foci, _coconut.NamedTuple("Remaining", [("trees", 'T.Iterator[T.Any]')]), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('trees',)  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        trees: T.Iterator[T.Any]  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (trees,) = _coconut.data_field_getters(1)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('trees',))  #52 (line in Coconut source)
if TYPE_CHECKING:  #43 (line in Coconut source)
    Foci: _coconut.typing.TypeAlias = NoFoci | Focus | Both | Lazily | Remaining  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    _coconut_union_Foci.__union_variants__ = (NoFoci, Focus, Both, Lazily, Remaining)  #43 (line in Coconut source)
    _coconut_union_Foci.__union__ = _coconut_union_Foci  #43 (line in Coconut source)
    Foci = _coconut_union_Foci  #43 (line in Coconut source)

@_coconut_tco  #69 (line in Coconut source)
def _next_focus(stack: T.Any) -> T.Any:  #69 (line in Coconut source)
    while True:  #69 (line in Coconut source)
        if not stack:  #70 (line in Coconut source)
            return None  #71 (line in Coconut source)
        top, rest = stack  #72 (line in Coconut source)
        _coconut_case_match_to_0 = top  #73 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #74 (line in Coconut source)
        if TYPE_CHECKING:  #74 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #74 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #74 (line in Coconut source)
            x = _coconut.unmatched  #74 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Focus):  #74 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Focus and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Focus, 'Focus', 1)  #74 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #74 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #74 (line in Coconut source)
                _coconut_case_match_check_0 = True  #74 (line in Coconut source)
        if _coconut_case_match_check_0:  #74 (line in Coconut source)
            x = _coconut_match_set_name_x  #74 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #74 (line in Coconut source)
            return (x, rest)  #75 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #76 (line in Coconut source)
                _coconut_match_set_name_left = _coconut.unmatched  #76 (line in Coconut source)
                _coconut_match_set_name_right = _coconut.unmatched  #76 (line in Coconut source)
                left = _coconut.unmatched  #76 (line in Coconut source)
                right = _coconut.unmatched  #76 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Both):  #76 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Both and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, Both, 'Both', 2)  #76 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #76 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_1[0]  #76 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_1[1]  #76 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_case_match_check_0:  #76 (line in Coconut source)
                left = _coconut_match_set_name_left  #76 (line in Coconut source)
                right = _coconut_match_set_name_right  #76 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #76 (line in Coconut source)
                try:  #77 (line in Coconut source)
                    _coconut_tre_check_0 = _next_focus is _coconut_recursive_func_0  #77 (line in Coconut source)
                except _coconut.NameError:  #77 (line in Coconut source)
                    _coconut_tre_check_0 = False  #77 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #77 (line in Coconut source)
                    (stack,) = ((left, (right, rest)),)  #77 (line in Coconut source)
                    continue  #77 (line in Coconut source)
                else:  #77 (line in Coconut source)
                    return _coconut_tail_call_of(_next_focus)((left, (right, rest)))  #77 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #78 (line in Coconut source)
            _coconut_case_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_case_match_check_0:  #78 (line in Coconut source)
                _coconut_case_match_check_0 = False  #78 (line in Coconut source)
                if not _coconut_case_match_check_0:  #78 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, NoFoci):  #78 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is NoFoci and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, NoFoci, 'NoFoci', 0)  #78 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #78 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #78 (line in Coconut source)

                if not _coconut_case_match_check_0:  #78 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #78 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #78 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #78 (line in Coconut source)

                if not _coconut_case_match_check_0:  #78 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, Blank):  #78 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Blank, 'Blank', 0)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #78 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #78 (line in Coconut source)

            if _coconut_case_match_check_0 is True:  #78 (line in Coconut source)
                try:  #79 (line in Coconut source)
                    _coconut_tre_check_0 = _next_focus is _coconut_recursive_func_0  #79 (line in Coconut source)
                except _coconut.NameError:  #79 (line in Coconut source)
                    _coconut_tre_check_0 = False  #79 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #79 (line in Coconut source)
                    (stack,) = (rest,)  #79 (line in Coconut source)
                    continue  #79 (line in Coconut source)
                else:  #79 (line in Coconut source)
                    return _coconut_tail_call_of(_next_focus)(rest)  #79 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #80 (line in Coconut source)
            if TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #80 (line in Coconut source)
                assert not _coconut.isinstance(top, (Focus, Both, NoFoci, _coconut.unhandled_data_type(Pure, 1)[0] or Pure, _coconut.unhandled_data_type(Blank, 0)[0] or Blank))  #80 (line in Coconut source)
            if (isinstance)(_coconut_case_match_to_0, Polymorphic):  #80 (line in Coconut source)
                _coconut_case_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #80 (line in Coconut source)
                if TYPE_CHECKING:  #80 (line in Coconut source)
                    assert _coconut.isinstance(top, Polymorphic)  #80 (line in Coconut source)
                try:  #81 (line in Coconut source)
                    _coconut_tre_check_0 = _next_focus is _coconut_recursive_func_0  #81 (line in Coconut source)
                except _coconut.NameError:  #81 (line in Coconut source)
                    _coconut_tre_check_0 = False  #81 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #81 (line in Coconut source)
                    (stack,) = (((asTypeOf)(top, NoFoci()), rest),)  #81 (line in Coconut source)
                    continue  #81 (line in Coconut source)
                else:  #81 (line in Coconut source)
                    return _coconut_tail_call_of(_next_focus)(((asTypeOf)(top, NoFoci()), rest))  #81 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #82 (line in Coconut source)
            if TYPE_CHECKING:  #82 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #82 (line in Coconut source)
                _coconut_match_set_name_trees = _coconut.unmatched  #82 (line in Coconut source)
                trees = _coconut.unmatched  #82 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Lazily):  #82 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Lazily and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Lazily, 'Lazily', 1)  #82 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #82 (line in Coconut source)
                    _coconut_match_set_name_trees = _coconut_match_temp_5[0]  #82 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_case_match_check_0:  #82 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #82 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #82 (line in Coconut source)
                try:  #83 (line in Coconut source)
                    _coconut_tre_check_0 = _next_focus is _coconut_recursive_func_0  #83 (line in Coconut source)
                except _coconut.NameError:  #83 (line in Coconut source)
                    _coconut_tre_check_0 = False  #83 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #83 (line in Coconut source)
                    (stack,) = ((Remaining(iter(trees)), rest),)  #83 (line in Coconut source)
                    continue  #83 (line in Coconut source)
                else:  #83 (line in Coconut source)
                    return _coconut_tail_call_of(_next_focus)((Remaining(iter(trees)), rest))  #83 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #84 (line in Coconut source)
            if TYPE_CHECKING:  #84 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #84 (line in Coconut source)
                _coconut_match_set_name_trees = _coconut.unmatched  #84 (line in Coconut source)
                trees = _coconut.unmatched  #84 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Remaining):  #84 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Remaining and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Remaining, 'Remaining', 1)  #84 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #84 (line in Coconut source)
                    _coconut_match_set_name_trees = _coconut_match_temp_6[0]  #84 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_case_match_check_0:  #84 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #84 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #84 (line in Coconut source)
                tree = next(trees, None)  #85 (line in Coconut source)
                try:  #86 (line in Coconut source)
                    _coconut_tre_check_0 = _next_focus is _coconut_recursive_func_0  #86 (line in Coconut source)
                except _coconut.NameError:  #86 (line in Coconut source)
                    _coconut_tre_check_0 = False  #86 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #86 (line in Coconut source)
                    (stack,) = (rest if tree is None else (tree, stack),)  #86 (line in Coconut source)
                    continue  #86 (line in Coconut source)
                else:  #86 (line in Coconut source)
                    return _coconut_tail_call_of(_next_focus)(rest if tree is None else (tree, stack))  #86 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #87 (line in Coconut source)
            if TYPE_CHECKING:  #87 (line in Coconut source)
                assert not _coconut.isinstance(top, (Lazily, Remaining))  #87 (line in Coconut source)
            raise TypeError(f"expected a Fold, but it gave a {type(top).__name__}")  #88 (line in Coconut source)
        return None  #69 (line in Coconut source)

_coconut_recursive_func_0 = _next_focus  #69 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_focus)  #69 (line in Coconut source)


def in_order(tree: T.Any) -> T.Iterator[T.Any]:  #91 (line in Coconut source)
    """The foci in a tree, lazily, from left to right (only once, since the tree can contain iterators)."""  #92 (line in Coconut source)
    return (iter)(unfold(_next_focus, (tree, ())))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(in_order)  #91 (line in Coconut source)


@instance(Const)  #96 (line in Coconut source)
class _ConstContravariant():  #97 (line in Coconut source)
    def __contramap__(self, func: T.Any) -> T.Any:  #98 (line in Coconut source)
        return self  #98 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #98 (line in Coconut source)

_READ_ONLY = "a Getter or a Fold can only be read from, not used to set or traverse"  #101 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def _contravariant(x: T.Any) -> bool:  #104 (line in Coconut source)
    if TYPE_CHECKING:  #105 (line in Coconut source)
        return (isinstance)(x, (Const, Foci)) or (defines)(x, "__contramap__")  #105 (line in Coconut source)
    else:  #105 (line in Coconut source)
        _coconut_tail_operand_0 = (isinstance)(x, (Const, Foci))  #105 (line in Coconut source)
        if _coconut_tail_operand_0:  #105 (line in Coconut source)
            return _coconut_tail_operand_0  #105 (line in Coconut source)
        return _coconut_tail_call_of((defines))(x, "__contramap__")  #105 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contravariant)  #104 (line in Coconut source)


class Blank(_coconut.collections.namedtuple("Blank", ()), Polymorphic):  #108 (line in Coconut source)
    """
    What a Fold with no foci gives before it's known what functor it's in:
    like pure(x), but there's no x, since it could only be read from.
    """  #112 (line in Coconut source)

    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ()  #108 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #108 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #108 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #108 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #108 (line in Coconut source)
        __iter_getitem__ = None  #108 (line in Coconut source)

    @_coconut_tco  #114 (line in Coconut source)
    def resolve_as(self, example: T.Any) -> T.Any:  #114 (line in Coconut source)
        if not _contravariant(example):  #115 (line in Coconut source)
            raise TypeError(_READ_ONLY)  #116 (line in Coconut source)
        return _coconut_tail_call_of(pure_as)((), example)  #117 (line in Coconut source)


    def __fmap__(self, func: T.Any) -> T.Any:  #119 (line in Coconut source)
        return self  #119 (line in Coconut source)


    def __ap__(self, other: T.Any) -> T.Any:  #121 (line in Coconut source)
        return self  #121 (line in Coconut source)


    def __bind__(self, func: T.Any) -> T.Any:  #123 (line in Coconut source)
        return self  #123 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #123 (line in Coconut source)

if TYPE_CHECKING:  #126 (line in Coconut source)
    def phantom(x: T.Any) -> T.Any:  #126 (line in Coconut source)
        """
    phantom :: (Functor f, Contravariant f) => f a -> f b
    -- x, as long as it's in a functor that ignores what it holds, as a
    --  Getter or Fold needs, since there's no way to put a new value back
    """  #126 (line in Coconut source)

        _coconut_case_item_0 = x  #133 (line in Coconut source)
        if _coconut.bool():  #133 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #133 (line in Coconut source)
            return _coconut_case_x_0  #133 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #134 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #134 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #134 (line in Coconut source)
            return Blank()  #134 (line in Coconut source)
        raise TypeError(_READ_ONLY)  #136 (line in Coconut source)


else:  #126 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #126 (line in Coconut source)
    def phantom(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)
        """
    phantom :: (Functor f, Contravariant f) => f a -> f b
    -- x, as long as it's in a functor that ignores what it holds, as a
    --  Getter or Fold needs, since there's no way to put a new value back
    """  #126 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #126 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #126 (line in Coconut source)
        if not _coconut_match_check_0:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #133 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #133 (line in Coconut source)
                if (_contravariant)(_coconut_match_temp_7):  #133 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #133 (line in Coconut source)
                    if not _coconut_match_kwargs:  #133 (line in Coconut source)
                        _coconut_match_check_0 = True  #133 (line in Coconut source)
            if _coconut_match_check_0:  #133 (line in Coconut source)
                x = _coconut_match_set_name_x  #133 (line in Coconut source)

                return x  #133 (line in Coconut source)

        if not _coconut_match_check_0:  #134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #134 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #134 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_8, Polymorphic):  #134 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #134 (line in Coconut source)
                    if not _coconut_match_kwargs:  #134 (line in Coconut source)
                        _coconut_match_check_0 = True  #134 (line in Coconut source)
            if _coconut_match_check_0:  #134 (line in Coconut source)
                x = _coconut_match_set_name_x  #134 (line in Coconut source)

                return Blank()  #134 (line in Coconut source)

        if not _coconut_match_check_0:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #135 (line in Coconut source)
            if _coconut_match_args_len == 1:  #135 (line in Coconut source)
                if not _coconut_match_kwargs:  #135 (line in Coconut source)
                    _coconut_match_check_0 = True  #135 (line in Coconut source)
            if _coconut_match_check_0:  #135 (line in Coconut source)

                raise TypeError(_READ_ONLY)  #136 (line in Coconut source)



        if _coconut_match_check_0 is False:  #126 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def phantom', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)




_end = object()  #139 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def _gather(results: T.Iterator[T.Any], pures: T.Any) -> T.Any:  #142 (line in Coconut source)
    first = next(results, _end)  #143 (line in Coconut source)
    before = lambda: [_coconut_obj[0] for _coconut_obj in (takewhile)(bool, iterate(_coconut.operator.itemgetter((1)), pures))][::-1]  #144 (line in Coconut source)
    _coconut_case_match_to_1 = first  #145 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #146 (line in Coconut source)
    if TYPE_CHECKING:  #146 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #146 (line in Coconut source)
    _coconut_case_match_check_1 = True  #146 (line in Coconut source)
    if _coconut_case_match_check_1:  #146 (line in Coconut source)
        _coconut_case_match_check_1 = False  #146 (line in Coconut source)
        if not _coconut_case_match_check_1:  #146 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #146 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_1, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #146 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #146 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #146 (line in Coconut source)

        if not _coconut_case_match_check_1:  #146 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Blank):  #146 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_case_match_to_1, Blank, 'Blank', 0)  #146 (line in Coconut source)
                if _coconut_match_temp_10 is not None:  #146 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #146 (line in Coconut source)

    if _coconut_case_match_check_1 is True:  #146 (line in Coconut source)
        if TYPE_CHECKING:  #146 (line in Coconut source)
            assert _coconut.isinstance(first, (Pure, Blank))  #146 (line in Coconut source)
        return _coconut_tail_call_of(_gather)(results, (first, pures))  #147 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #148 (line in Coconut source)
        if TYPE_CHECKING:  #148 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #148 (line in Coconut source)
            assert not _coconut.isinstance(first, (_coconut.unhandled_data_type(Pure, 1)[0] or Pure, Blank))  #148 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Foci):  #148 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_1, Foci, 'Foci', 0)  # type: _coconut_matched_fields  #148 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #148 (line in Coconut source)
                _coconut_case_match_check_1 = True  #148 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #148 (line in Coconut source)
            if TYPE_CHECKING:  #148 (line in Coconut source)
                assert _coconut.isinstance(first, Foci)  #148 (line in Coconut source)
            return Both(first, Remaining(results))  #149 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #150 (line in Coconut source)
        if TYPE_CHECKING:  #150 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #150 (line in Coconut source)
            assert not _coconut.isinstance(first, _coconut.unhandled_data_type(Foci, 0)[0] or Foci)  #150 (line in Coconut source)
        _coconut_case_match_check_1 = True  #150 (line in Coconut source)
        if _coconut_case_match_check_1 and not (first is _end):  #150 (line in Coconut source)
            _coconut_case_match_check_1 = False  #150 (line in Coconut source)

        if _coconut_case_match_check_1 is True:  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                assert first is _end  #150 (line in Coconut source)
            return _coconut_tail_call_of(traverse)(ident, before())  #151 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #152 (line in Coconut source)
        return _coconut_tail_call_of(traverse)(ident, [*before(), first, *results])  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gather)  #142 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def in_sequence(results: _coconut.typing.Iterable[T.Any]) -> T.Any:  #156 (line in Coconut source)
    """sequenceA(list(results)), except that it's lazy for a fold."""  #157 (line in Coconut source)
    return _coconut_tail_call_of(_gather)(iter(results), ())  #158 (line in Coconut source)


# Profunctors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(in_sequence)  #156 (line in Coconut source)


class Indexed(_coconut.NamedTuple("Indexed", [("runIndexed", '_coconut.typing.Callable[[T.Any, T.Any], T.Any]')]), Wrapper):  #164 (line in Coconut source)
    """
    newtype Indexed i a b = Indexed {runIndexed :: i -> a -> b}
    -- an optic given an Indexed function calls it with each focus's index;
    --  an optic with no indices of its own passes on the ones from the
    --  optic outside it, so itraversed .. _1 has the indices of itraversed
    """  #170 (line in Coconut source)

    __slots__ = ()  #164 (line in Coconut source)
    _coconut_is_data = True  #164 (line in Coconut source)
    __match_args__ = ('runIndexed',)  #164 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #164 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #164 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #164 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #164 (line in Coconut source)
    def __eq__(self, other):  #164 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #164 (line in Coconut source)
    def __hash__(self):  #164 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #164 (line in Coconut source)
    if not TYPE_CHECKING:  #164 (line in Coconut source)
        runIndexed: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #164 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #164 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #164 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #164 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #164 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #164 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runIndexed,) = _coconut.data_field_getters(1)  #164 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #164 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #164 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #164 (line in Coconut source)
        __iter_getitem__ = None  #164 (line in Coconut source)

    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Indexed:  #172 (line in Coconut source)
        return Indexed(  #172 (line in Coconut source)
            lambda i, x: g(self.runIndexed(i, f(x))))  #173 (line in Coconut source)


    def __first__(self) -> Indexed:  #176 (line in Coconut source)
        if TYPE_CHECKING:  #176 (line in Coconut source)
            _coconut_lambda_0 = (lambda i, _coconut_lambda_arg_1: ([((self.runIndexed(i, x), y)) for [x, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #177 (line in Coconut source)
        else:  #176 (line in Coconut source)
            @_coconut_match_params('2 i, _coconut_match_arg_1')  #176 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #176 (line in Coconut source)
                if TYPE_CHECKING:  #176 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut.unmatched  #176 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #176 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #176 (line in Coconut source)
                    i = _coconut.unmatched  #177 (line in Coconut source)
                    x = _coconut.unmatched  #177 (line in Coconut source)
                    y = _coconut.unmatched  #177 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #176 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #176 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #176 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #176 (line in Coconut source)
                if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("i" not in _coconut_match_kwargs)):  #176 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (i, (x, y))', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[0]  #176 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #176 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 2)):  #176 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (i, (x, y))', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12[0]  #176 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_12[1]  #176 (line in Coconut source)
                if _coconut_match_kwargs:  #176 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (i, (x, y))', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)
                i = _coconut_match_set_name_i  #176 (line in Coconut source)
                x = _coconut_match_set_name_x  #176 (line in Coconut source)
                y = _coconut_match_set_name_y  #176 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #176 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (i, (x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #176 (line in Coconut source)
                return (self.runIndexed(i, x), y)  #177 (line in Coconut source)

        return Indexed(  #176 (line in Coconut source)
            ((lambda i, _coconut_lambda_arg_1: ([((self.runIndexed(i, x), y)) for [x, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #177 (line in Coconut source)


    def __second__(self) -> Indexed:  #180 (line in Coconut source)
        if TYPE_CHECKING:  #180 (line in Coconut source)
            _coconut_lambda_1 = (lambda i, _coconut_lambda_arg_1: ([((x, self.runIndexed(i, y))) for [x, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #181 (line in Coconut source)
        else:  #180 (line in Coconut source)
            @_coconut_match_params('2 i, _coconut_match_arg_1')  #180 (line in Coconut source)
            def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #180 (line in Coconut source)
                if TYPE_CHECKING:  #180 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut.unmatched  #180 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #180 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #180 (line in Coconut source)
                    i = _coconut.unmatched  #181 (line in Coconut source)
                    x = _coconut.unmatched  #181 (line in Coconut source)
                    y = _coconut.unmatched  #181 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #180 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #180 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #180 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #180 (line in Coconut source)
                if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("i" not in _coconut_match_kwargs)):  #180 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (i, (x, y))', _coconut_match_args, _coconut_match_kwargs)  #180 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[0]  #180 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #180 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2)):  #180 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (i, (x, y))', _coconut_match_args, _coconut_match_kwargs)  #180 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_13[0]  #180 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_13[1]  #180 (line in Coconut source)
                if _coconut_match_kwargs:  #180 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (i, (x, y))', _coconut_match_args, _coconut_match_kwargs)  #180 (line in Coconut source)
                i = _coconut_match_set_name_i  #180 (line in Coconut source)
                x = _coconut_match_set_name_x  #180 (line in Coconut source)
                y = _coconut_match_set_name_y  #180 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #180 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (i, (x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #180 (line in Coconut source)
                return (x, self.runIndexed(i, y))  #181 (line in Coconut source)

        return Indexed(  #180 (line in Coconut source)
            ((lambda i, _coconut_lambda_arg_1: ([((x, self.runIndexed(i, y))) for [x, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #181 (line in Coconut source)


    def __left__(self) -> Indexed:  #184 (line in Coconut source)
        return Indexed(  #184 (line in Coconut source)
            lambda i, e: either(lambda x: Left(self.runIndexed(i, x)), Right, e))  #185 (line in Coconut source)


    def __right__(self) -> Indexed:  #188 (line in Coconut source)
        return Indexed(  #188 (line in Coconut source)
            lambda i, e: either(Left, lambda x: Right(self.runIndexed(i, x)), e))  #189 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runIndexed',))  #188 (line in Coconut source)

class Exchange(_coconut.NamedTuple("Exchange", [("there", '_coconut.typing.Callable[[T.Any], T.Any]'), ("back", '_coconut.typing.Callable[[T.Any], T.Any]')])):  #193 (line in Coconut source)
    """
    data Exchange a b s t = Exchange (s -> a) (b -> t)
    -- the two directions of an Iso
    """  #197 (line in Coconut source)

    __slots__ = ()  #193 (line in Coconut source)
    _coconut_is_data = True  #193 (line in Coconut source)
    __match_args__ = ('there', 'back')  #193 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #193 (line in Coconut source)
    def __eq__(self, other):  #193 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #193 (line in Coconut source)
    def __hash__(self):  #193 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #193 (line in Coconut source)
    if not TYPE_CHECKING:  #193 (line in Coconut source)
        there: _coconut.typing.Callable[[T.Any], T.Any]  #193 (line in Coconut source)
        back: _coconut.typing.Callable[[T.Any], T.Any]  #193 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #193 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #193 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #193 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #193 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #193 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (there, back,) = _coconut.data_field_getters(2)  #193 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #193 (line in Coconut source)

    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Exchange:  #199 (line in Coconut source)
        return Exchange(  #199 (line in Coconut source)
            _coconut_base_compose(f, (self.there, 0, False)), _coconut_base_compose(self.back, (g, 0, False)))  #200 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('there', 'back'))  #199 (line in Coconut source)

class Market(_coconut.NamedTuple("Market", [("build", '_coconut.typing.Callable[[T.Any], T.Any]'), ("match_", '_coconut.typing.Callable[[T.Any], Either]')])):  #204 (line in Coconut source)
    """
    data Market a b s t = Market (b -> t) (s -> Either t a)
    -- the two directions of a Prism
    """  #208 (line in Coconut source)

    __slots__ = ()  #204 (line in Coconut source)
    _coconut_is_data = True  #204 (line in Coconut source)
    __match_args__ = ('build', 'match_')  #204 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #204 (line in Coconut source)
    def __eq__(self, other):  #204 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #204 (line in Coconut source)
    def __hash__(self):  #204 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #204 (line in Coconut source)
    if not TYPE_CHECKING:  #204 (line in Coconut source)
        build: _coconut.typing.Callable[[T.Any], T.Any]  #204 (line in Coconut source)
        match_: _coconut.typing.Callable[[T.Any], Either]  #204 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #204 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #204 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #204 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #204 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #204 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (build, match_,) = _coconut.data_field_getters(2)  #204 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #204 (line in Coconut source)

    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> Market:  #210 (line in Coconut source)
        return Market(_coconut_base_compose(self.build, (g, 0, False)), _coconut_base_compose(f, (self.match_, 0, False), (_coconut_partial(either, _coconut_base_compose(g, (Left, 0, False)), Right), 0, False)))  #211 (line in Coconut source)


    def __left__(self) -> Market:  #213 (line in Coconut source)
        return Market(  #213 (line in Coconut source)
            _coconut_base_compose(self.build, (Left, 0, False)),  #214 (line in Coconut source)
            lambda e: either(  #215 (line in Coconut source)
                lambda x: either(_coconut_base_compose(Left, (Left, 0, False)), Right, self.match_(x)), _coconut_base_compose(Right, (Left, 0, False)), e))  #216 (line in Coconut source)


    def __right__(self) -> Market:  #220 (line in Coconut source)
        return Market(  #220 (line in Coconut source)
            _coconut_base_compose(self.build, (Right, 0, False)),  #221 (line in Coconut source)
            lambda e: either(  #222 (line in Coconut source)
                _coconut_base_compose(Left, (Left, 0, False)), lambda x: either(_coconut_base_compose(Right, (Left, 0, False)), Right, self.match_(x)), e))  #223 (line in Coconut source)


    # Making optics:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('build', 'match_'))  #220 (line in Coconut source)

@_coconut_tco  #231 (line in Coconut source)
def run_at(k: T.Any, i: T.Any, x: T.Any) -> T.Any:  #231 (line in Coconut source)
    """k(x), giving k the index i if it takes one."""  #232 (line in Coconut source)
    if (_coconut.isinstance)(k, Indexed):  #233 (line in Coconut source)
        return _coconut_tail_call_of(k.runIndexed)(i, x)  #233 (line in Coconut source)
    return _coconut_tail_call_of(k)(x)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run_at)  #231 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def applied(optic: Optic, k: T.Any, s: T.Any) -> T.Any:  #236 (line in Coconut source)
    """optic(k)(s) (the index is () if nothing in the optic has one)."""  #237 (line in Coconut source)
    return _coconut_tail_call_of(run_at)(optic(k), (), s)  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applied)  #236 (line in Coconut source)


if TYPE_CHECKING:  #241 (line in Coconut source)
    @_coconut_tco  #241 (line in Coconut source)
    def plain(run: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], T.Any], T.Any], k: T.Any) -> T.Any:  #241 (line in Coconut source)
        """
    The optic for run(k, s), a van Laarhoven traversal that has no indices
    of its own, applied to a profunctor.
    """  #241 (line in Coconut source)

        if _coconut.isinstance(k, Indexed):  #247 (line in Coconut source)
            _coconut_case_k_0 = k  #247 (line in Coconut source)
            return Indexed(lambda i, s: run(_coconut_partial(_coconut_case_k_0.runIndexed, i), s))  #247 (line in Coconut source)
        _coconut_case_k_1 = k  #248 (line in Coconut source)
        if (defines)(_coconut_case_k_1, "__wander__"):  #248 (line in Coconut source)
            return method(_coconut_case_k_1, "__wander__")(  #248 (line in Coconut source)
                lambda func: _coconut_partial(run, func))  #249 (line in Coconut source)
        _coconut_case_k_2 = _coconut_sentinel  #251 (line in Coconut source)
        if callable(_coconut_case_k_2):  #251 (line in Coconut source)
            return _coconut_partial(run, _coconut_case_k_2)  #251 (line in Coconut source)
        _coconut_case_k_3 = _coconut_sentinel  #252 (line in Coconut source)
        raise TypeError(  #253 (line in Coconut source)
            f"expected an Iso or a Prism, since a {type(_coconut_case_k_3).__name__} can't go through any other optic")  #254 (line in Coconut source)


else:  #241 (line in Coconut source)
    @_coconut_tco  #241 (line in Coconut source)
    @_coconut_match_params('0 run, k', {"run": '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], T.Any], T.Any]', "k": 'T.Any', "return": 'T.Any'})  #241 (line in Coconut source)
    def plain(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #241 (line in Coconut source)
        """
    The optic for run(k, s), a van Laarhoven traversal that has no indices
    of its own, applied to a profunctor.
    """  #241 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #241 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #241 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #241 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #241 (line in Coconut source)
        if not _coconut_match_check_1:  #247 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #247 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #247 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #247 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_14  #247 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_15, Indexed):  #247 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_15  #247 (line in Coconut source)
                    if not _coconut_match_kwargs:  #247 (line in Coconut source)
                        _coconut_match_check_1 = True  #247 (line in Coconut source)
            if _coconut_match_check_1:  #247 (line in Coconut source)
                run = _coconut_match_set_name_run  #247 (line in Coconut source)
                k = _coconut_match_set_name_k  #247 (line in Coconut source)

                return Indexed(lambda i, s: run(_coconut_partial(k.runIndexed, i), s))  #247 (line in Coconut source)

        if not _coconut_match_check_1:  #248 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #248 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)):  #248 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #248 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #248 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_16  #248 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_17  #248 (line in Coconut source)
                if not _coconut_match_kwargs:  #248 (line in Coconut source)
                    _coconut_match_check_1 = True  #248 (line in Coconut source)
            if _coconut_match_check_1:  #248 (line in Coconut source)
                run = _coconut_match_set_name_run  #248 (line in Coconut source)
                k = _coconut_match_set_name_k  #248 (line in Coconut source)
                if (defines)(k, "__wander__"):  #248 (line in Coconut source)

                    return _coconut_tail_call_of(method(k, "__wander__"))(  #248 (line in Coconut source)
                        lambda func: _coconut_partial(run, func))  #249 (line in Coconut source)
                else:  #248 (line in Coconut source)
                    _coconut_match_check_1 = False  #248 (line in Coconut source)

        if not _coconut_match_check_1:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #251 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)):  #251 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #251 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #251 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_18  #251 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_19  #251 (line in Coconut source)
                if not _coconut_match_kwargs:  #251 (line in Coconut source)
                    _coconut_match_check_1 = True  #251 (line in Coconut source)
            if _coconut_match_check_1:  #251 (line in Coconut source)
                run = _coconut_match_set_name_run  #251 (line in Coconut source)
                k = _coconut_match_set_name_k  #251 (line in Coconut source)
                if callable(k):  #251 (line in Coconut source)

                    return _coconut_partial(run, k)  #251 (line in Coconut source)
                else:  #251 (line in Coconut source)
                    _coconut_match_check_1 = False  #251 (line in Coconut source)

        if not _coconut_match_check_1:  #252 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #252 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)):  #252 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #252 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_20  #252 (line in Coconut source)
                if not _coconut_match_kwargs:  #252 (line in Coconut source)
                    _coconut_match_check_1 = True  #252 (line in Coconut source)
            if _coconut_match_check_1:  #252 (line in Coconut source)
                k = _coconut_match_set_name_k  #252 (line in Coconut source)

                raise TypeError(  #253 (line in Coconut source)
                    f"expected an Iso or a Prism, since a {type(k).__name__} can't go through any other optic")  #254 (line in Coconut source)



        if _coconut_match_check_1 is False:  #241 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def plain', _coconut_match_args, _coconut_match_kwargs)  #241 (line in Coconut source)




if TYPE_CHECKING:  #258 (line in Coconut source)
    @_coconut_tco  #258 (line in Coconut source)
    def withIndices(run: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any, T.Any], T.Any], T.Any], T.Any], k: T.Any) -> T.Any:  #258 (line in Coconut source)
        """The optic for run(k, s), where k takes an index and then a focus, applied to a profunctor."""  #258 (line in Coconut source)

        if _coconut.isinstance(k, Indexed):  #261 (line in Coconut source)
            _coconut_case_k_4 = k  #261 (line in Coconut source)
            return _coconut_partial(run, _coconut_case_k_4.runIndexed)  #261 (line in Coconut source)
        return plain(lambda func, s: run(lambda _, x: func(x), s), k)  #262 (line in Coconut source)


else:  #258 (line in Coconut source)
    @_coconut_tco  #258 (line in Coconut source)
    @_coconut_match_params('0 run, k', {"run": '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any, T.Any], T.Any], T.Any], T.Any]', "k": 'T.Any', "return": 'T.Any'})  #258 (line in Coconut source)
    def withIndices(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #258 (line in Coconut source)
        """The optic for run(k, s), where k takes an index and then a focus, applied to a profunctor."""  #258 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #258 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #258 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #258 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #258 (line in Coconut source)
        if not _coconut_match_check_2:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #261 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)):  #261 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #261 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #261 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_21  #261 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_22, Indexed):  #261 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_22  #261 (line in Coconut source)
                    if not _coconut_match_kwargs:  #261 (line in Coconut source)
                        _coconut_match_check_2 = True  #261 (line in Coconut source)
            if _coconut_match_check_2:  #261 (line in Coconut source)
                run = _coconut_match_set_name_run  #261 (line in Coconut source)
                k = _coconut_match_set_name_k  #261 (line in Coconut source)

                return _coconut_partial(run, k.runIndexed)  #261 (line in Coconut source)

        if not _coconut_match_check_2:  #262 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #262 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)):  #262 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #262 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #262 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_23  #262 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_24  #262 (line in Coconut source)
                if not _coconut_match_kwargs:  #262 (line in Coconut source)
                    _coconut_match_check_2 = True  #262 (line in Coconut source)
            if _coconut_match_check_2:  #262 (line in Coconut source)
                run = _coconut_match_set_name_run  #262 (line in Coconut source)
                k = _coconut_match_set_name_k  #262 (line in Coconut source)

                return _coconut_tail_call_of(plain)(lambda func, s: run(lambda _, x: func(x), s), k)  #262 (line in Coconut source)



        if _coconut_match_check_2 is False:  #258 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withIndices', _coconut_match_args, _coconut_match_kwargs)  #258 (line in Coconut source)




def together(run: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any], T.Any], T.Any], *funcs: T.Any) -> T.Any:  #265 (line in Coconut source)
    """What to do with a structure given what several optics made of the same k."""  #266 (line in Coconut source)
    return (  #267 (line in Coconut source)
        _coconut_partial(run, funcs) if not any(((_coconut.isinstance)(func, Indexed) for func in funcs))  #268 (line in Coconut source)
        else Indexed(lambda i, s: run([_coconut_partial(run_at, func, i) for func in funcs], s)))  #269 (line in Coconut source)


# Looking at and replacing all of an optic's foci at once:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(together)  #265 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def foci(optic: Optic, s: T.Any) -> _coconut.typing.Iterable[T.Any]:  #276 (line in Coconut source)
    """The foci of an optic, lazily."""  #277 (line in Coconut source)
    return _coconut_tail_call_of(in_order)(applied(optic, Focus, s))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foci)  #276 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def foci_from(optic: Optic, i: T.Any, s: T.Any) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]:  #281 (line in Coconut source)
    """Each focus of an optic with its index, where i is the index of s."""  #282 (line in Coconut source)
    return _coconut_tail_call_of(in_order)(run_at(optic(Indexed(lambda j, x: Focus((j, x)))), i, s))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foci_from)  #281 (line in Coconut source)


def _next_or(x: T.Any, stack: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #286 (line in Coconut source)
    return stack or (x, ())  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_or)  #286 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def refill(optic: Optic, s: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #289 (line in Coconut source)
    """s with its foci replaced by xs, in order, for as many as there are."""  #290 (line in Coconut source)
    _coconut_where_stack_0 = reduce(lambda rest, x: (x, rest), list(xs)[::-1], ())  #292 (line in Coconut source)


    return _coconut_tail_call_of(evalState)(applied(optic, lambda x: state(_coconut_partial(_next_or, x)), s), _coconut_where_stack_0)  #291 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(refill)  #289 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def onFoci(  #295 (line in Coconut source)
    optic: Optic,  #296 (line in Coconut source)
    choose: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any, T.Any], T.Any], _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]], _coconut.typing.Iterable[T.Any]],  #297 (line in Coconut source)
    k: T.Any  #298 (line in Coconut source)
    ) -> T.Any:  #299 (line in Coconut source)
    """
    An optic that handles all the foci of another one together:
    choose(run, pairs) gets the (index, focus) pairs, and gives an action
    for each of them, in order (or for only the first few), such as
    run(index, focus), or pure(focus) to leave it alone.
    """  #305 (line in Coconut source)

    @_coconut_tco  #307 (line in Coconut source)
    def go(run: _coconut.typing.Callable[[T.Any, T.Any], T.Any], i: T.Any, s: T.Any) -> T.Any:  #307 (line in Coconut source)
        results = in_sequence(choose(run, foci_from(optic, i, s)))  #308 (line in Coconut source)
        # (if nothing changed, there's no need to rebuild s, which a Fold couldn't do)
        if (isinstance)(results, Pure) and all(  #310 (line in Coconut source)
            (new is old for new, (_, old) in zip(results.val, foci_from(optic, i, s)))):  #311 (line in Coconut source)
            return _coconut_tail_call_of(pure)(s)  #313 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_partial(refill, optic, s), results)  #314 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T})  #307 (line in Coconut source)


    if (_coconut.isinstance)(k, Indexed):  #317 (line in Coconut source)
        return Indexed(_coconut_partial(go, k.runIndexed))  #317 (line in Coconut source)
    return _coconut_tail_call_of(plain)(lambda func, s: go(lambda _, x: func(x), (), s), k)  #318 (line in Coconut source)


#: the value of a fold with no foci
if not TYPE_CHECKING: _coconut_lazy_annotate_def(onFoci)  #295 (line in Coconut source)


nothing_seen = Const(mempty)  #323 (line in Coconut source)


__all__ = [  #326 (line in Coconut source)
    "run_identity",  #327 (line in Coconut source)
    "Foci",  #328 (line in Coconut source)
    "NoFoci",  #329 (line in Coconut source)
    "Focus",  #330 (line in Coconut source)
    "Both",  #331 (line in Coconut source)
    "Lazily",  #332 (line in Coconut source)
    "Remaining",  #333 (line in Coconut source)
    "in_order",  #334 (line in Coconut source)
    "phantom",  #335 (line in Coconut source)
    "Blank",  #336 (line in Coconut source)
    "in_sequence",  #337 (line in Coconut source)
    "Indexed",  #338 (line in Coconut source)
    "Exchange",  #339 (line in Coconut source)
    "Market",  #340 (line in Coconut source)
    "run_at",  #341 (line in Coconut source)
    "applied",  #342 (line in Coconut source)
    "plain",  #343 (line in Coconut source)
    "withIndices",  #344 (line in Coconut source)
    "together",  #345 (line in Coconut source)
    "foci",  #346 (line in Coconut source)
    "foci_from",  #347 (line in Coconut source)
    "refill",  #348 (line in Coconut source)
    "onFoci",  #349 (line in Coconut source)
    "nothing_seen"]  #350 (line in Coconut source)
