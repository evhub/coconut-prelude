#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7d2a5843

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Barbies/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Barbies (the barbies package): records that can change what they wear, as
functors from functors. Data.Functor.Barbie has the functions of records with
one functor, Data.Functor.Transformer those of monad transformers and the
like, and Barbies.Bi those of records with two; this module has them all.

    data Person[F](name: Wear[F, str], age: Wear[F, int])

    btraverse(ident, Person(getLine, readLn))    # do each field's action
    bzipWith((x, y) => x `alt` y, given, saved)  # what's given, or else saved

A Person[Maybe] is also a type to Aeson, Read, QuickCheck, and everything else
that works from types: its age is a Maybe[int].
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

from prelude.base.classes import fmap  #18 (line in Coconut source)
from prelude.base.classes import mappend  #18 (line in Coconut source)
from prelude.base.classes import pure  #18 (line in Coconut source)
from prelude.base.newtype import Wrapper  #19 (line in Coconut source)
from prelude.base.types import either  #20 (line in Coconut source)
from prelude.Barbies.Bi import btmap  #21 (line in Coconut source)
from prelude.Barbies.Bi import btmap1  #21 (line in Coconut source)
from prelude.Barbies.Bi import bttraverse  #21 (line in Coconut source)
from prelude.Barbies.Bi import bttraverse1  #21 (line in Coconut source)
from prelude.Barbies.Bi import btfor1  #21 (line in Coconut source)
from prelude.Barbies.Bi import bttraverse_  #21 (line in Coconut source)
from prelude.Barbies.Bi import btfoldMap  #21 (line in Coconut source)
from prelude.Barbies.Bi import btpure  #21 (line in Coconut source)
from prelude.Barbies.Bi import btpure1  #21 (line in Coconut source)
from prelude.Barbies.Bi import btprod  #21 (line in Coconut source)
from prelude.Barbies.Bi import Flip  #21 (line in Coconut source)
from prelude.Data.Bifunctor import first  #34 (line in Coconut source)
from prelude.Data.Bitraversable import bitraverse  #35 (line in Coconut source)
from prelude.Data.Functor.Barbie import Wear  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import bmap  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import btraverse  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import bfor  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import btraverse_  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import bfor_  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import bfoldMap  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import bsequence  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import bsequence_  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import bdistribute  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import bdistribute_  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import bcotraverse  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import bdecompose  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import brecompose  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import bpure  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import bprod  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import bzip  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import bunzip  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import bzipWith  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import bzipWith3  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import bzipWith4  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import baddDicts  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import bmapC  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import btraverseC  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import bforC  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import bdicts  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import bpureC  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import bmempty  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import bfoldMapC  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import bzipWithC  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import bzipWith3C  #36 (line in Coconut source)
from prelude.Data.Functor.Barbie import bzipWith4C  #36 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #70 (line in Coconut source)
from prelude.Data.Functor.Transformer import tmap  #71 (line in Coconut source)
from prelude.Data.Functor.Transformer import ttraverse  #71 (line in Coconut source)
from prelude.Data.Functor.Transformer import tfor  #71 (line in Coconut source)
from prelude.Data.Functor.Transformer import ttraverse_  #71 (line in Coconut source)
from prelude.Data.Functor.Transformer import tfor_  #71 (line in Coconut source)
from prelude.Data.Functor.Transformer import tfoldMap  #71 (line in Coconut source)
from prelude.Data.Functor.Transformer import tsequence  #71 (line in Coconut source)
from prelude.Data.Functor.Transformer import tsequence_  #71 (line in Coconut source)
from prelude.Data.Functor.Transformer import tdistribute  #71 (line in Coconut source)
from prelude.Data.Functor.Transformer import tdistribute_  #71 (line in Coconut source)
from prelude.Data.Functor.Transformer import tcotraverse  #71 (line in Coconut source)
from prelude.Data.Functor.Transformer import tdecompose  #71 (line in Coconut source)
from prelude.Data.Functor.Transformer import trecompose  #71 (line in Coconut source)
from prelude.Data.Functor.Transformer import tpure  #71 (line in Coconut source)
from prelude.Data.Functor.Transformer import tprod  #71 (line in Coconut source)
from prelude.Data.Functor.Transformer import tzip  #71 (line in Coconut source)
from prelude.Data.Functor.Transformer import tunzip  #71 (line in Coconut source)
from prelude.Data.Functor.Transformer import tzipWith  #71 (line in Coconut source)
from prelude.Data.Functor.Transformer import tzipWith3  #71 (line in Coconut source)
from prelude.Data.Functor.Transformer import tzipWith4  #71 (line in Coconut source)
from prelude.Data.Functor.Transformer import taddDicts  #71 (line in Coconut source)
from prelude.Data.Functor.Transformer import tmapC  #71 (line in Coconut source)
from prelude.Data.Functor.Transformer import ttraverseC  #71 (line in Coconut source)
from prelude.Data.Functor.Transformer import tforC  #71 (line in Coconut source)
from prelude.Data.Functor.Transformer import tlift  #71 (line in Coconut source)
from prelude.Data.Functor.Transformer import tjoin  #71 (line in Coconut source)
from prelude.Data.Functor.Transformer import tembed  #71 (line in Coconut source)
from prelude.Data.Void import Void  #100 (line in Coconut source)


class Container(_coconut.NamedTuple("Container", [("getContainer", 'T.Any')]), Wrapper):  #103 (line in Coconut source)
    """
    newtype Container b a = Container {getContainer :: b (Const a)}
    -- a record whose fields all have the same type, as a Functor (and a
    --  Foldable, a Traversable, and an Applicative)
    """  #108 (line in Coconut source)

    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('getContainer',)  #103 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #103 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #103 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        getContainer: T.Any  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getContainer,) = _coconut.data_field_getters(1)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #103 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #103 (line in Coconut source)
        __iter_getitem__ = None  #103 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> Container:  #110 (line in Coconut source)
        return Container(  #110 (line in Coconut source)
            bmap(_coconut_partial(first, func), self.getContainer))  #111 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[T.Any]:  #114 (line in Coconut source)
        return (bfoldMap((lambda x: [x.getConst,]), self.getContainer) or [])  #115 (line in Coconut source)


    @_coconut_tco  #118 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #118 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Container, btraverse(_coconut_partial(bitraverse, func, pure), self.getContainer))  #119 (line in Coconut source)


    def __pure__(self, x: T.Any) -> Container:  #121 (line in Coconut source)
        return Container(  #121 (line in Coconut source)
            bpure(type(self.getContainer), Const(x)))  #122 (line in Coconut source)


    def __ap__(self, other: Container) -> Container:  #125 (line in Coconut source)
        return Container(  #125 (line in Coconut source)
            bzipWith(  #126 (line in Coconut source)
                lambda f, x: Const(f.getConst(x.getConst)),  #127 (line in Coconut source)
                self.getContainer,  #128 (line in Coconut source)
                other.getContainer))  #129 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=  #125 (line in Coconut source)
            ('getContainer',))  #129 (line in Coconut source)

class ErrorContainer(_coconut.NamedTuple("ErrorContainer", [("getErrorContainer", 'T.Any')]), Wrapper):  #134 (line in Coconut source)
    """
    newtype ErrorContainer b e = ErrorContainer {getErrorContainer :: b (Either e)}
    -- a record whose fields wear Eithers, as a Functor of its errors
    """  #138 (line in Coconut source)

    __slots__ = ()  #134 (line in Coconut source)
    _coconut_is_data = True  #134 (line in Coconut source)
    __match_args__ = ('getErrorContainer',)  #134 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #134 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #134 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #134 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #134 (line in Coconut source)
    def __eq__(self, other):  #134 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        getErrorContainer: T.Any  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getErrorContainer,) = _coconut.data_field_getters(1)  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #134 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #134 (line in Coconut source)
        __iter_getitem__ = None  #134 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> ErrorContainer:  #140 (line in Coconut source)
        return ErrorContainer(  #140 (line in Coconut source)
            bmap(_coconut_partial(first, func), self.getErrorContainer))  #141 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[T.Any]:  #144 (line in Coconut source)
        return bfoldMap(_coconut_lambda_partial(either, lambda e: [e,], const([])), self.getErrorContainer) or []  #145 (line in Coconut source)


    @_coconut_tco  #147 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #147 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(ErrorContainer,  #150 (line in Coconut source)
            btraverse(  #148 (line in Coconut source)
            _coconut_partial(bitraverse, func, pure), self.getErrorContainer))  #149 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getErrorContainer',))  #148 (line in Coconut source)

class Barbie(_coconut.NamedTuple("Barbie", [("getBarbie", 'T.Any')]), Wrapper):  #153 (line in Coconut source)
    """
    newtype Barbie b f = Barbie {getBarbie :: b f}
    -- a record as a Monoid, each of whose fields is mappended to the other's
    """  #157 (line in Coconut source)

    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ('getBarbie',)  #153 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #153 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #153 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        getBarbie: T.Any  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #153 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getBarbie,) = _coconut.data_field_getters(1)  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #153 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #153 (line in Coconut source)
        __iter_getitem__ = None  #153 (line in Coconut source)

    def __mappend__(self, other: Barbie) -> Barbie:  #159 (line in Coconut source)
        return Barbie(  #159 (line in Coconut source)
            bzipWith(mappend, self.getBarbie, other.getBarbie))  #160 (line in Coconut source)


    def __mempty__(self) -> Barbie:  #163 (line in Coconut source)
        return Barbie(bmempty(type(self.getBarbie)))  #163 (line in Coconut source)


    def __bmap__(self, func: T.Any) -> Barbie:  #165 (line in Coconut source)
        return Barbie(bmap(func, self.getBarbie))  #165 (line in Coconut source)


    @_coconut_tco  #167 (line in Coconut source)
    def __btraverse__(self, func: T.Any) -> T.Any:  #167 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Barbie, btraverse(func, self.getBarbie))  #168 (line in Coconut source)


    def __bprod__(self, other: Barbie) -> Barbie:  #170 (line in Coconut source)
        return Barbie(  #170 (line in Coconut source)
            bprod(self.getBarbie, other.getBarbie))  #171 (line in Coconut source)


    def __baddDicts__(self) -> Barbie:  #174 (line in Coconut source)
        return Barbie(baddDicts(self.getBarbie))  #174 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getBarbie',))  #174 (line in Coconut source)

_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #177 (line in Coconut source)
class Unit(_coconut.collections.namedtuple("Unit", ()), _coconut.typing.Generic[_coconut_typevar_F_0]):  #177 (line in Coconut source)
    """
    data Unit f = Unit
    -- a record with no fields
    """  #181 (line in Coconut source)

    __slots__ = ()  #177 (line in Coconut source)
    _coconut_is_data = True  #177 (line in Coconut source)
    __match_args__ = ()  #177 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #177 (line in Coconut source)
    def __eq__(self, other):  #177 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #177 (line in Coconut source)
    def __hash__(self):  #177 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #177 (line in Coconut source)
    if not TYPE_CHECKING:  #177 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #177 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #177 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #177 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #177 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #177 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #177 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #177 (line in Coconut source)

    def __mappend__(self, other: Unit[T.Any]) -> Unit[T.Any]:  #183 (line in Coconut source)
        return self  #183 (line in Coconut source)


    @staticmethod  #185 (line in Coconut source)
    def __mempty__() -> Unit[T.Any]:  #186 (line in Coconut source)
        return Unit()  #186 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #186 (line in Coconut source)

__all__ = [  #189 (line in Coconut source)
    "Wear",  #190 (line in Coconut source)
    "bmap",  #191 (line in Coconut source)
    "btraverse",  #192 (line in Coconut source)
    "bfor",  #193 (line in Coconut source)
    "btraverse_",  #194 (line in Coconut source)
    "bfor_",  #195 (line in Coconut source)
    "bfoldMap",  #196 (line in Coconut source)
    "bsequence",  #197 (line in Coconut source)
    "bsequence_",  #198 (line in Coconut source)
    "bdistribute",  #199 (line in Coconut source)
    "bdistribute_",  #200 (line in Coconut source)
    "bcotraverse",  #201 (line in Coconut source)
    "bdecompose",  #202 (line in Coconut source)
    "brecompose",  #203 (line in Coconut source)
    "bpure",  #204 (line in Coconut source)
    "bprod",  #205 (line in Coconut source)
    "bzip",  #206 (line in Coconut source)
    "bunzip",  #207 (line in Coconut source)
    "bzipWith",  #208 (line in Coconut source)
    "bzipWith3",  #209 (line in Coconut source)
    "bzipWith4",  #210 (line in Coconut source)
    "baddDicts",  #211 (line in Coconut source)
    "bmapC",  #212 (line in Coconut source)
    "btraverseC",  #213 (line in Coconut source)
    "bforC",  #214 (line in Coconut source)
    "bdicts",  #215 (line in Coconut source)
    "bpureC",  #216 (line in Coconut source)
    "bmempty",  #217 (line in Coconut source)
    "bfoldMapC",  #218 (line in Coconut source)
    "bzipWithC",  #219 (line in Coconut source)
    "bzipWith3C",  #220 (line in Coconut source)
    "bzipWith4C",  #221 (line in Coconut source)
    "tmap",  #222 (line in Coconut source)
    "ttraverse",  #223 (line in Coconut source)
    "tfor",  #224 (line in Coconut source)
    "ttraverse_",  #225 (line in Coconut source)
    "tfor_",  #226 (line in Coconut source)
    "tfoldMap",  #227 (line in Coconut source)
    "tsequence",  #228 (line in Coconut source)
    "tsequence_",  #229 (line in Coconut source)
    "tdistribute",  #230 (line in Coconut source)
    "tdistribute_",  #231 (line in Coconut source)
    "tcotraverse",  #232 (line in Coconut source)
    "tdecompose",  #233 (line in Coconut source)
    "trecompose",  #234 (line in Coconut source)
    "tpure",  #235 (line in Coconut source)
    "tprod",  #236 (line in Coconut source)
    "tzip",  #237 (line in Coconut source)
    "tunzip",  #238 (line in Coconut source)
    "tzipWith",  #239 (line in Coconut source)
    "tzipWith3",  #240 (line in Coconut source)
    "tzipWith4",  #241 (line in Coconut source)
    "taddDicts",  #242 (line in Coconut source)
    "tmapC",  #243 (line in Coconut source)
    "ttraverseC",  #244 (line in Coconut source)
    "tforC",  #245 (line in Coconut source)
    "tlift",  #246 (line in Coconut source)
    "tjoin",  #247 (line in Coconut source)
    "tembed",  #248 (line in Coconut source)
    "btmap",  #249 (line in Coconut source)
    "btmap1",  #250 (line in Coconut source)
    "bttraverse",  #251 (line in Coconut source)
    "bttraverse1",  #252 (line in Coconut source)
    "btfor1",  #253 (line in Coconut source)
    "bttraverse_",  #254 (line in Coconut source)
    "btfoldMap",  #255 (line in Coconut source)
    "btpure",  #256 (line in Coconut source)
    "btpure1",  #257 (line in Coconut source)
    "btprod",  #258 (line in Coconut source)
    "Flip",  #259 (line in Coconut source)
    "Container",  #260 (line in Coconut source)
    "ErrorContainer",  #261 (line in Coconut source)
    "Barbie",  #262 (line in Coconut source)
    "Unit",  #263 (line in Coconut source)
    "Void"]  #264 (line in Coconut source)
