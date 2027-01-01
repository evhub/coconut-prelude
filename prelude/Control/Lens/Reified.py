#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x46662013

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Control/Lens/Reified.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Lens.Reified: optics as values with type class instances of their
own, for combining what several of them see.

    # name and age together, from whatever has them
    summary = Getter(_name) |> liftA2$((n, a) => f"{n}, {a}", ?, Getter(_age))
    person ^. summary.runGetter

Any optic can be stored in a data structure without these: here they're for
Getter and Fold, which are Applicatives and Monads (like functions and lists).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.classes import mappend  #15 (line in Coconut source)
from prelude.base.classes import mempty  #15 (line in Coconut source)
from prelude.base.newtype import Wrapper  #16 (line in Coconut source)
from prelude.Control.Lens.Fold import folding  #17 (line in Coconut source)
from prelude.Control.Lens.Fold import ifolding  #17 (line in Coconut source)
from prelude.Control.Lens.Getter import to  #18 (line in Coconut source)
from prelude.Control.Lens.Getter import ito  #18 (line in Coconut source)
from prelude.Control.Lens.Getter import view  #18 (line in Coconut source)
from prelude.Control.Lens.Getter import iview  #18 (line in Coconut source)
from prelude.Control.Lens.Internal import foci  #19 (line in Coconut source)
from prelude.Control.Lens.Internal import foci_from  #19 (line in Coconut source)
from prelude.Control.Lens import Type as _Type  #20 (line in Coconut source)


class Lens(_coconut.NamedTuple("Lens", [("runLens", '_Type.Lens')]), Wrapper):  #23 (line in Coconut source)
    """newtype ReifiedLens s t a b = Lens {runLens :: Lens s t a b}"""  #24 (line in Coconut source)


    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('runLens',)  #23 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        runLens: _Type.Lens  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runLens,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #23 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #23 (line in Coconut source)
        __iter_getitem__ = None  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runLens',))  #23 (line in Coconut source)

class IndexedLens(_coconut.NamedTuple("IndexedLens", [("runIndexedLens", '_Type.IndexedLens')]), Wrapper):  #27 (line in Coconut source)
    """newtype ReifiedIndexedLens i s t a b = IndexedLens {runIndexedLens :: IndexedLens i s t a b}"""  #28 (line in Coconut source)


    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('runIndexedLens',)  #27 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        runIndexedLens: _Type.IndexedLens  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runIndexedLens,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #27 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #27 (line in Coconut source)
        __iter_getitem__ = None  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runIndexedLens',))  #27 (line in Coconut source)

class Traversal(_coconut.NamedTuple("Traversal", [("runTraversal", '_Type.Traversal')]), Wrapper):  #31 (line in Coconut source)
    """newtype ReifiedTraversal s t a b = Traversal {runTraversal :: Traversal s t a b}"""  #32 (line in Coconut source)


    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('runTraversal',)  #31 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        runTraversal: _Type.Traversal  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runTraversal,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #31 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #31 (line in Coconut source)
        __iter_getitem__ = None  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runTraversal',))  #31 (line in Coconut source)

class IndexedTraversal(_coconut.NamedTuple("IndexedTraversal", [("runIndexedTraversal", '_Type.IndexedTraversal')]), Wrapper):  #35 (line in Coconut source)
    """newtype ReifiedIndexedTraversal i s t a b = IndexedTraversal {runIndexedTraversal :: …}"""  #36 (line in Coconut source)


    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('runIndexedTraversal',)  #35 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #35 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #35 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        runIndexedTraversal: _Type.IndexedTraversal  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runIndexedTraversal,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #35 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #35 (line in Coconut source)
        __iter_getitem__ = None  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runIndexedTraversal',))  #35 (line in Coconut source)

class Setter(_coconut.NamedTuple("Setter", [("runSetter", '_Type.Setter')]), Wrapper):  #39 (line in Coconut source)
    """newtype ReifiedSetter s t a b = Setter {runSetter :: Setter s t a b}"""  #40 (line in Coconut source)


    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('runSetter',)  #39 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        runSetter: _Type.Setter  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runSetter,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #39 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #39 (line in Coconut source)
        __iter_getitem__ = None  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runSetter',))  #39 (line in Coconut source)

class IndexedSetter(_coconut.NamedTuple("IndexedSetter", [("runIndexedSetter", '_Type.IndexedSetter')]), Wrapper):  #43 (line in Coconut source)
    """newtype ReifiedIndexedSetter i s t a b = IndexedSetter {runIndexedSetter :: …}"""  #44 (line in Coconut source)


    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('runIndexedSetter',)  #43 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #43 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #43 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        runIndexedSetter: _Type.IndexedSetter  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runIndexedSetter,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #43 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #43 (line in Coconut source)
        __iter_getitem__ = None  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runIndexedSetter',))  #43 (line in Coconut source)

class Iso(_coconut.NamedTuple("Iso", [("runIso", '_Type.Iso')]), Wrapper):  #47 (line in Coconut source)
    """newtype ReifiedIso s t a b = Iso {runIso :: Iso s t a b}"""  #48 (line in Coconut source)


    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('runIso',)  #47 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #47 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #47 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        runIso: _Type.Iso  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runIso,) = _coconut.data_field_getters(1)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #47 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #47 (line in Coconut source)
        __iter_getitem__ = None  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runIso',))  #47 (line in Coconut source)

class Prism(_coconut.NamedTuple("Prism", [("runPrism", '_Type.Prism')]), Wrapper):  #51 (line in Coconut source)
    """newtype ReifiedPrism s t a b = Prism {runPrism :: Prism s t a b}"""  #52 (line in Coconut source)


    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('runPrism',)  #51 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #51 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #51 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        runPrism: _Type.Prism  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runPrism,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #51 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #51 (line in Coconut source)
        __iter_getitem__ = None  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runPrism',))  #51 (line in Coconut source)

class Getter(_coconut.NamedTuple("Getter", [("runGetter", '_Type.Getter')]), Wrapper):  #55 (line in Coconut source)
    """
    newtype ReifiedGetter s a = Getter {runGetter :: Getter s a}
    -- a Monad in the same way as functions, and a Semigroup if what it gets is
    """  #59 (line in Coconut source)

    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('runGetter',)  #55 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        runGetter: _Type.Getter  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runGetter,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #55 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #55 (line in Coconut source)
        __iter_getitem__ = None  #55 (line in Coconut source)

    @classmethod  #61 (line in Coconut source)
    def __pure__(cls, x: T.Any) -> Getter:  #62 (line in Coconut source)
        return Getter(to(const(x)))  #62 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Getter:  #64 (line in Coconut source)
        return Getter(  #64 (line in Coconut source)
            _coconut_forward_compose(to(func), self.runGetter))  #65 (line in Coconut source)


    def __ap__(self, other: Getter) -> Getter:  #68 (line in Coconut source)
        return Getter(  #68 (line in Coconut source)
            to(lambda s: view(self.runGetter, s)(view(other.runGetter, s))))  #69 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[T.Any], Getter]) -> Getter:  #72 (line in Coconut source)
        return Getter(  #72 (line in Coconut source)
            to(lambda s: view(func(view(self.runGetter, s)).runGetter, s)))  #73 (line in Coconut source)


    def __mappend__(self, other: Getter) -> Getter:  #76 (line in Coconut source)
        return Getter(  #76 (line in Coconut source)
            to(lambda s: mappend(view(self.runGetter, s), view(other.runGetter, s))))  #77 (line in Coconut source)


    @staticmethod  #80 (line in Coconut source)
    def __mempty__() -> Getter:  #81 (line in Coconut source)
        return Getter(to(const(mempty)))  #81 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runGetter',))  #81 (line in Coconut source)

class IndexedGetter(_coconut.NamedTuple("IndexedGetter", [("runIndexedGetter", '_Type.IndexedGetter')]), Wrapper):  #84 (line in Coconut source)
    """newtype ReifiedIndexedGetter i s a = IndexedGetter {runIndexedGetter :: IndexedGetter i s a}"""  #85 (line in Coconut source)

    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('runIndexedGetter',)  #84 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #84 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #84 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        runIndexedGetter: _Type.IndexedGetter  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runIndexedGetter,) = _coconut.data_field_getters(1)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #84 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #84 (line in Coconut source)
        __iter_getitem__ = None  #84 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> IndexedGetter:  #87 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #87 (line in Coconut source)
            if TYPE_CHECKING:  #87 (line in Coconut source)
                s = _coconut.typing.cast(_coconut.typing.Any, None)  #88 (line in Coconut source)
            else:  #87 (line in Coconut source)
                try: s = _coconut_lambda_locals_0['s'] if 's' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #87 (line in Coconut source)
                except _coconut.NameError: pass  #87 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #87 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #87 (line in Coconut source)
                if TYPE_CHECKING:  #87 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut.unmatched  #87 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #87 (line in Coconut source)
                    i = _coconut.unmatched  #88 (line in Coconut source)
                    x = _coconut.unmatched  #88 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #87 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #87 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #87 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #87 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #87 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #87 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #87 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_0[0]  #87 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[1]  #87 (line in Coconut source)
                if _coconut_match_kwargs:  #87 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)
                i = _coconut_match_set_name_i  #87 (line in Coconut source)
                x = _coconut_match_set_name_x  #87 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #87 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #87 (line in Coconut source)
                return (i, func(x))  #88 (line in Coconut source)

            return _coconut_lambda_0  #87 (line in Coconut source)
        return IndexedGetter(  #87 (line in Coconut source)
            ito(lambda s: ((_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: s, )))))(iview(self.runIndexedGetter, s))))  #88 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runIndexedGetter',))  #87 (line in Coconut source)

class Fold(_coconut.NamedTuple("Fold", [("runFold", '_Type.Fold')]), Wrapper):  #92 (line in Coconut source)
    """
    newtype ReifiedFold s a = Fold {runFold :: Fold s a}
    -- a Monad and an Alternative in the same way as (functions to) lists;
    --  <> and <|> give one's foci and then the other's
    """  #97 (line in Coconut source)

    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('runFold',)  #92 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #92 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #92 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        runFold: _Type.Fold  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runFold,) = _coconut.data_field_getters(1)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #92 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #92 (line in Coconut source)
        __iter_getitem__ = None  #92 (line in Coconut source)

    @classmethod  #99 (line in Coconut source)
    def __pure__(cls, x: T.Any) -> Fold:  #100 (line in Coconut source)
        return Fold(to(const(x)))  #100 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Fold:  #102 (line in Coconut source)
        return Fold(_coconut_forward_compose(to(func), self.runFold))  #102 (line in Coconut source)


    def __ap__(self, other: Fold) -> Fold:  #104 (line in Coconut source)
        return Fold(  #104 (line in Coconut source)
            folding(  #105 (line in Coconut source)
                lambda s: (f(x) for f in foci(self.runFold, s) for x in foci(other.runFold, s))))  #106 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[T.Any], Fold]) -> Fold:  #110 (line in Coconut source)
        return Fold(  #110 (line in Coconut source)
            folding(  #111 (line in Coconut source)
                lambda s: (y for x in foci(self.runFold, s) for y in foci(func(x).runFold, s))))  #112 (line in Coconut source)


    def __alt__(self, other: Fold) -> Fold:  #116 (line in Coconut source)
        return Fold(  #116 (line in Coconut source)
            folding(lambda s: _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: foci(self.runFold, s), lambda: foci(other.runFold, s))))))  #117 (line in Coconut source)


    @staticmethod  #120 (line in Coconut source)
    def __empty__() -> Fold:  #121 (line in Coconut source)
        return Fold(folding(const(())))  #121 (line in Coconut source)


    @_coconut_tco  #123 (line in Coconut source)
    def __mappend__(self, other: Fold) -> Fold:  #123 (line in Coconut source)
        return _coconut_tail_call_of(self.__alt__)(other)  #123 (line in Coconut source)


    @staticmethod  #125 (line in Coconut source)
    @_coconut_tco  #126 (line in Coconut source)
    def __mempty__() -> Fold:  #126 (line in Coconut source)
        return _coconut_tail_call_of(Fold.__empty__)()  #126 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runFold',))  #126 (line in Coconut source)

class IndexedFold(_coconut.NamedTuple("IndexedFold", [("runIndexedFold", '_Type.IndexedFold')]), Wrapper):  #129 (line in Coconut source)
    """
    newtype ReifiedIndexedFold i s a = IndexedFold {runIndexedFold :: IndexedFold i s a}
    """  #132 (line in Coconut source)

    __slots__ = ()  #129 (line in Coconut source)
    _coconut_is_data = True  #129 (line in Coconut source)
    __match_args__ = ('runIndexedFold',)  #129 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #129 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #129 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #129 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #129 (line in Coconut source)
    def __eq__(self, other):  #129 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #129 (line in Coconut source)
    def __hash__(self):  #129 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #129 (line in Coconut source)
    if not TYPE_CHECKING:  #129 (line in Coconut source)
        runIndexedFold: _Type.IndexedFold  #129 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #129 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #129 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #129 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #129 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #129 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runIndexedFold,) = _coconut.data_field_getters(1)  #129 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #129 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #129 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #129 (line in Coconut source)
        __iter_getitem__ = None  #129 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> IndexedFold:  #134 (line in Coconut source)
        return IndexedFold(  #134 (line in Coconut source)
            ifolding(lambda s: ((i, func(x)) for i, x in foci_from(self.runIndexedFold, (), s))))  #135 (line in Coconut source)


    def __mappend__(self, other: IndexedFold) -> IndexedFold:  #138 (line in Coconut source)
        return IndexedFold(  #138 (line in Coconut source)
            ifolding(  #139 (line in Coconut source)
                lambda s: _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: foci_from(self.runIndexedFold, (), s), lambda: foci_from(  #140 (line in Coconut source)
                    other.runIndexedFold, (), s))))))  #141 (line in Coconut source)


    @staticmethod  #146 (line in Coconut source)
    def __mempty__() -> IndexedFold:  #147 (line in Coconut source)
        return IndexedFold(ifolding(const(())))  #147 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runIndexedFold',))  #147 (line in Coconut source)

if TYPE_CHECKING:  #150 (line in Coconut source)
    ReifiedLens = _coconut.TypeAliasType("ReifiedLens", 'Lens')  # type: _coconut.typing.TypeAlias  #150 (line in Coconut source)
else:  #150 (line in Coconut source)
    ReifiedLens = _coconut_type_alias('ReifiedLens', 'Lens', _coconut.globals())  #150 (line in Coconut source)

if TYPE_CHECKING:  #151 (line in Coconut source)
    ReifiedIndexedLens = _coconut.TypeAliasType("ReifiedIndexedLens", 'IndexedLens')  # type: _coconut.typing.TypeAlias  #151 (line in Coconut source)
else:  #151 (line in Coconut source)
    ReifiedIndexedLens = _coconut_type_alias('ReifiedIndexedLens', 'IndexedLens', _coconut.globals())  #151 (line in Coconut source)

if TYPE_CHECKING:  #152 (line in Coconut source)
    ReifiedTraversal = _coconut.TypeAliasType("ReifiedTraversal", 'Traversal')  # type: _coconut.typing.TypeAlias  #152 (line in Coconut source)
else:  #152 (line in Coconut source)
    ReifiedTraversal = _coconut_type_alias('ReifiedTraversal', 'Traversal', _coconut.globals())  #152 (line in Coconut source)

if TYPE_CHECKING:  #153 (line in Coconut source)
    ReifiedIndexedTraversal = _coconut.TypeAliasType("ReifiedIndexedTraversal", 'IndexedTraversal')  # type: _coconut.typing.TypeAlias  #153 (line in Coconut source)
else:  #153 (line in Coconut source)
    ReifiedIndexedTraversal = _coconut_type_alias('ReifiedIndexedTraversal', 'IndexedTraversal', _coconut.globals())  #153 (line in Coconut source)

if TYPE_CHECKING:  #154 (line in Coconut source)
    ReifiedSetter = _coconut.TypeAliasType("ReifiedSetter", 'Setter')  # type: _coconut.typing.TypeAlias  #154 (line in Coconut source)
else:  #154 (line in Coconut source)
    ReifiedSetter = _coconut_type_alias('ReifiedSetter', 'Setter', _coconut.globals())  #154 (line in Coconut source)

if TYPE_CHECKING:  #155 (line in Coconut source)
    ReifiedIndexedSetter = _coconut.TypeAliasType("ReifiedIndexedSetter", 'IndexedSetter')  # type: _coconut.typing.TypeAlias  #155 (line in Coconut source)
else:  #155 (line in Coconut source)
    ReifiedIndexedSetter = _coconut_type_alias('ReifiedIndexedSetter', 'IndexedSetter', _coconut.globals())  #155 (line in Coconut source)

if TYPE_CHECKING:  #156 (line in Coconut source)
    ReifiedIso = _coconut.TypeAliasType("ReifiedIso", 'Iso')  # type: _coconut.typing.TypeAlias  #156 (line in Coconut source)
else:  #156 (line in Coconut source)
    ReifiedIso = _coconut_type_alias('ReifiedIso', 'Iso', _coconut.globals())  #156 (line in Coconut source)

if TYPE_CHECKING:  #157 (line in Coconut source)
    ReifiedPrism = _coconut.TypeAliasType("ReifiedPrism", 'Prism')  # type: _coconut.typing.TypeAlias  #157 (line in Coconut source)
else:  #157 (line in Coconut source)
    ReifiedPrism = _coconut_type_alias('ReifiedPrism', 'Prism', _coconut.globals())  #157 (line in Coconut source)

if TYPE_CHECKING:  #158 (line in Coconut source)
    ReifiedGetter = _coconut.TypeAliasType("ReifiedGetter", 'Getter')  # type: _coconut.typing.TypeAlias  #158 (line in Coconut source)
else:  #158 (line in Coconut source)
    ReifiedGetter = _coconut_type_alias('ReifiedGetter', 'Getter', _coconut.globals())  #158 (line in Coconut source)

if TYPE_CHECKING:  #159 (line in Coconut source)
    ReifiedIndexedGetter = _coconut.TypeAliasType("ReifiedIndexedGetter", 'IndexedGetter')  # type: _coconut.typing.TypeAlias  #159 (line in Coconut source)
else:  #159 (line in Coconut source)
    ReifiedIndexedGetter = _coconut_type_alias('ReifiedIndexedGetter', 'IndexedGetter', _coconut.globals())  #159 (line in Coconut source)

if TYPE_CHECKING:  #160 (line in Coconut source)
    ReifiedFold = _coconut.TypeAliasType("ReifiedFold", 'Fold')  # type: _coconut.typing.TypeAlias  #160 (line in Coconut source)
else:  #160 (line in Coconut source)
    ReifiedFold = _coconut_type_alias('ReifiedFold', 'Fold', _coconut.globals())  #160 (line in Coconut source)

if TYPE_CHECKING:  #161 (line in Coconut source)
    ReifiedIndexedFold = _coconut.TypeAliasType("ReifiedIndexedFold", 'IndexedFold')  # type: _coconut.typing.TypeAlias  #161 (line in Coconut source)
else:  #161 (line in Coconut source)
    ReifiedIndexedFold = _coconut_type_alias('ReifiedIndexedFold', 'IndexedFold', _coconut.globals())  #161 (line in Coconut source)



__all__ = [  #164 (line in Coconut source)
    "Lens",  #165 (line in Coconut source)
    "IndexedLens",  #166 (line in Coconut source)
    "Traversal",  #167 (line in Coconut source)
    "IndexedTraversal",  #168 (line in Coconut source)
    "Setter",  #169 (line in Coconut source)
    "IndexedSetter",  #170 (line in Coconut source)
    "Iso",  #171 (line in Coconut source)
    "Prism",  #172 (line in Coconut source)
    "Getter",  #173 (line in Coconut source)
    "IndexedGetter",  #174 (line in Coconut source)
    "Fold",  #175 (line in Coconut source)
    "IndexedFold",  #176 (line in Coconut source)
    "ReifiedLens",  #177 (line in Coconut source)
    "ReifiedIndexedLens",  #178 (line in Coconut source)
    "ReifiedTraversal",  #179 (line in Coconut source)
    "ReifiedIndexedTraversal",  #180 (line in Coconut source)
    "ReifiedSetter",  #181 (line in Coconut source)
    "ReifiedIndexedSetter",  #182 (line in Coconut source)
    "ReifiedIso",  #183 (line in Coconut source)
    "ReifiedPrism",  #184 (line in Coconut source)
    "ReifiedGetter",  #185 (line in Coconut source)
    "ReifiedIndexedGetter",  #186 (line in Coconut source)
    "ReifiedFold",  #187 (line in Coconut source)
    "ReifiedIndexedFold"]  #188 (line in Coconut source)
