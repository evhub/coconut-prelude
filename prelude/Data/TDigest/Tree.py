#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2ef4c138

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/TDigest/Tree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.TDigest.Tree (the tdigest package): digests that are balanced trees of
centroids, in order.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import math as _math  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.foldable import toList  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.io import putStr  #10 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.Data.TDigest.Internal import Centroid  #12 (line in Coconut source)
from prelude.Data.TDigest.Internal import Mean  #12 (line in Coconut source)
from prelude.Data.TDigest.Internal import Weight  #12 (line in Coconut source)
from prelude.Data.TDigest.Internal import _combined  #12 (line in Coconut source)
from prelude.Data.TDigest.Postprocess import HistBin  #13 (line in Coconut source)
from prelude.Data.TDigest.Postprocess import cdf  #13 (line in Coconut source)
from prelude.Data.TDigest.Postprocess import histogram  #13 (line in Coconut source)
from prelude.Data.TDigest.Postprocess import histogramFromCentroids  #13 (line in Coconut source)
from prelude.Data.TDigest.Postprocess import icdf  #13 (line in Coconut source)
from prelude.Data.TDigest.Postprocess import mean  #13 (line in Coconut source)
from prelude.Data.TDigest.Postprocess import median  #13 (line in Coconut source)
from prelude.Data.TDigest.Postprocess import quantile  #13 (line in Coconut source)
from prelude.Data.TDigest.Postprocess import stddev  #13 (line in Coconut source)
from prelude.Data.TDigest.Postprocess import variance  #13 (line in Coconut source)


class _coconut_union__Tree(_coconut.union_base):  #27 (line in Coconut source)
    """
    A centroid, between those with lower and higher means, with how many there are and
    how much they weigh together.
    """  #31 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    if TYPE_CHECKING:  #27 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Nil], _coconut.typing.Type[_Node]], ...]]'  #27 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Tree]]'  #27 (line in Coconut source)
    else:  #27 (line in Coconut source)
        _coconut_union_variants = ('_Nil', '_Node')  #27 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Tree = _coconut.class_named(_coconut_py_str('_Tree'))(_coconut_union__Tree)  #27 (line in Coconut source)
class _Nil(_coconut_union__Tree, _coconut.collections.namedtuple("_Nil", ()), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ()  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)


class _Node(_coconut_union__Tree, _coconut.NamedTuple("_Node", [("size", 'int'), ("center", 'Mean'), ("weight", 'Weight'), ("total", 'Weight'), ("left", '_Tree'), ("right", '_Tree')]), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('size', 'center', 'weight', 'total', 'left', 'right')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        size: int  #34 (line in Coconut source)
        center: Mean  #34 (line in Coconut source)
        weight: Weight  #34 (line in Coconut source)
        total: Weight  #34 (line in Coconut source)
        left: _Tree  #34 (line in Coconut source)
        right: _Tree  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size, center, weight, total, left, right,) = _coconut.data_field_getters(6)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size', 'center', 'weight', 'total', 'left', 'right'))  #34 (line in Coconut source)


if TYPE_CHECKING:  #27 (line in Coconut source)
    _Tree: _coconut.typing.TypeAlias = _Nil | _Node  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    _coconut_union__Tree.__union_variants__ = (_Nil, _Node)  #27 (line in Coconut source)
    _coconut_union__Tree.__union__ = _coconut_union__Tree  #27 (line in Coconut source)
    _Tree = _coconut_union__Tree  #27 (line in Coconut source)

class TDigest(_coconut.NamedTuple("TDigest", [("compression", 'int'), ("tree", '_Tree')])):  #44 (line in Coconut source)
    """
    data TDigest (compression :: Nat)
    -- a digest of numbers, which are close together at the ends and further apart in
    --  the middle. The higher compression is, the more it keeps: 25 is good for most
    --  uses, and 100 for percentiles that have to be close. (In Haskell, that's part of
    --  its type)
    """  #51 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('compression', 'tree')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        compression: int  #44 (line in Coconut source)
        tree: _Tree  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (compression, tree,) = _coconut.data_field_getters(2)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    def __new__(cls, compression: int, tree: _Tree=_Nil()):  #44 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (compression, tree))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #44 (line in Coconut source)
        _field_defaults = {"tree": __new__.__defaults__[0]}  #44 (line in Coconut source)

    def __mempty__(self) -> TDigest:  #52 (line in Coconut source)
        return TDigest(self.compression)  #52 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __mappend__(self, other: TDigest) -> TDigest:  #54 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(  #54 (line in Coconut source)
            tree=_compressed(  #55 (line in Coconut source)
                self.compression, _merged(self.compression, self.tree, other.tree)))  #56 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def __histogram__(self) -> Maybe[_coconut.typing.Sequence[HistBin]]:  #60 (line in Coconut source)
        return _coconut_tail_call_of(histogram)(histogramFromCentroids(getCentroids(self)))  #61 (line in Coconut source)


    @_coconut_tco  #63 (line in Coconut source)
    def __totalWeight__(self) -> Weight:  #63 (line in Coconut source)
        return _coconut_tail_call_of(_total)(self.tree)  #63 (line in Coconut source)


    # Trees:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('compression', 'tree'))  #63 (line in Coconut source)

def _size(tree: _Tree) -> int:  #69 (line in Coconut source)
    return tree.size if (_coconut.isinstance)(tree, _Node) else 0  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_size)  #69 (line in Coconut source)


def _total(tree: _Tree) -> Weight:  #72 (line in Coconut source)
    return tree.total if (_coconut.isinstance)(tree, _Node) else 0.0  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_total)  #72 (line in Coconut source)


def _node(x: Mean, w: Weight, left: _Tree, right: _Tree) -> _Tree:  #75 (line in Coconut source)
    return _Node(  #75 (line in Coconut source)
        1 + _size(left) + _size(right), x, w, w + _total(left) + _total(right), left, right)  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_node)  #75 (line in Coconut source)


if TYPE_CHECKING:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def _balanced(x: Mean, w: Weight, left: _Tree, right: _Tree) -> _Tree:  #80 (line in Coconut source)
        """
    _node(x, w, left, right), turned if one side has more than three times as much as the
    other.
    """  #80 (line in Coconut source)

        if _size(left) + _size(right) <= 1:  #86 (line in Coconut source)
            return _node(x, w, left, right)  #87 (line in Coconut source)
        if _coconut.isinstance(right, _Node):  #92 (line in Coconut source)
            rx = right.center  #98 (line in Coconut source)
            rw = right.weight  #99 (line in Coconut source)
            _coconut_case_near_0 = right.left  #93 (line in Coconut source)
            _coconut_case_far_0 = right.right  #93 (line in Coconut source)
            _coconut_case_right_0 = right  #93 (line in Coconut source)
            if _coconut_case_right_0.size > 3 * _size(left):  #93 (line in Coconut source)
                return (_node(rx, rw, _node(x, w, left, _coconut_case_near_0), _coconut_case_far_0) if (_coconut.isinstance)(  #95 (line in Coconut source)
                    _coconut_case_near_0, _Nil) or _coconut_case_near_0.size < 2 * _size(_coconut_case_far_0)  #96 (line in Coconut source)
                    else _node(  #97 (line in Coconut source)
                        _coconut_case_near_0.center,  #98 (line in Coconut source)
                        _coconut_case_near_0.weight,  #99 (line in Coconut source)
                        _node(x, w, left, _coconut_case_near_0.left),  #100 (line in Coconut source)
                        _node(rx, rw, _coconut_case_near_0.right, _coconut_case_far_0)))  #101 (line in Coconut source)
        if _coconut.isinstance(left, _Node):  #107 (line in Coconut source)
            _coconut_case_left_0 = lx = lw = _coconut_case_far_1 = _coconut_case_near_1 = _coconut_sentinel  #104 (line in Coconut source)
            if _coconut_case_left_0.size > 3 * _size(right):  #109 (line in Coconut source)
                return (_node(lx, lw, _coconut_case_far_1, _node(x, w, _coconut_case_near_1, right))  #111 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_case_near_1, _Nil) or _coconut_case_near_1.size < 2 * _size(_coconut_case_far_1)  #112 (line in Coconut source)
                    else _node(  #113 (line in Coconut source)
                        _coconut_case_near_1.center,  #114 (line in Coconut source)
                        _coconut_case_near_1.weight,  #115 (line in Coconut source)
                        _node(lx, lw, _coconut_case_far_1, _coconut_case_near_1.left),  #116 (line in Coconut source)
                        _node(x, w, _coconut_case_near_1.right, right)))  #117 (line in Coconut source)
        return _node(x, w, left, right)  #120 (line in Coconut source)


else:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    @_coconut_match_params('0 x, w, left, right', {"x": 'Mean', "w": 'Weight', "left": '_Tree', "right": '_Tree', "return": '_Tree'})  #80 (line in Coconut source)
    def _balanced(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)
        """
    _node(x, w, left, right), turned if one side has more than three times as much as the
    other.
    """  #80 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #80 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #80 (line in Coconut source)
        if not _coconut_match_check_0:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("w" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("left" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("right" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #86 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("w")  #86 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("left")  #86 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("right")  #86 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #86 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_1  #86 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_2  #86 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_match_temp_3  #86 (line in Coconut source)
                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                    _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                x = _coconut_match_set_name_x  #86 (line in Coconut source)
                w = _coconut_match_set_name_w  #86 (line in Coconut source)
                left = _coconut_match_set_name_left  #86 (line in Coconut source)
                right = _coconut_match_set_name_right  #86 (line in Coconut source)
                if _size(left) + _size(right) <= 1:  #86 (line in Coconut source)

                    return _coconut_tail_call_of(_node)(x, w, left, right)  #87 (line in Coconut source)
                else:  #86 (line in Coconut source)
                    _coconut_match_check_0 = False  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("w" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("left" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("right" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #88 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("w")  #88 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("left")  #88 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("right")  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, _Node):  #88 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #88 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_5  #88 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_6  #88 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_7  #88 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is _Node and _coconut.len(_coconut_match_temp_7) == 6 else _coconut_match_data_fields(_coconut_match_temp_7, _Node, '_Node', 6)  #88 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_rx = _coconut_match_temp_8[1]  #88 (line in Coconut source)
                        _coconut_match_set_name_rw = _coconut_match_temp_8[2]  #88 (line in Coconut source)
                        _coconut_match_set_name_near = _coconut_match_temp_8[4]  #88 (line in Coconut source)
                        _coconut_match_set_name_far = _coconut_match_temp_8[5]  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                x = _coconut_match_set_name_x  #88 (line in Coconut source)
                w = _coconut_match_set_name_w  #88 (line in Coconut source)
                left = _coconut_match_set_name_left  #88 (line in Coconut source)
                right = _coconut_match_set_name_right  #88 (line in Coconut source)
                rx = _coconut_match_set_name_rx  #88 (line in Coconut source)
                rw = _coconut_match_set_name_rw  #88 (line in Coconut source)
                near = _coconut_match_set_name_near  #88 (line in Coconut source)
                far = _coconut_match_set_name_far  #88 (line in Coconut source)
                if right.size > 3 * _size(left):  #93 (line in Coconut source)

                    if (_coconut.isinstance)(near, _Nil) or near.size < 2 * _size(far):  #96 (line in Coconut source)
                        return _coconut_tail_call_of(_node)(rx, rw, _node(x, w, left, near), far)  #95 (line in Coconut source)
                    return _coconut_tail_call_of(_node)(  #97 (line in Coconut source)
                            near.center,  #98 (line in Coconut source)
                            near.weight,  #99 (line in Coconut source)
                            _node(x, w, left, near.left),  #100 (line in Coconut source)
                            _node(rx, rw, near.right, far))  #101 (line in Coconut source)
                else:  #93 (line in Coconut source)
                    _coconut_match_check_0 = False  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("w" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("left" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("right" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #104 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("w")  #104 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("left")  #104 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("right")  #104 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, _Node):  #104 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #104 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_10  #104 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_11  #104 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is _Node and _coconut.len(_coconut_match_temp_11) == 6 else _coconut_match_data_fields(_coconut_match_temp_11, _Node, '_Node', 6)  #104 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_12  #104 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #104 (line in Coconut source)
                        _coconut_match_set_name_lx = _coconut_match_temp_13[1]  #104 (line in Coconut source)
                        _coconut_match_set_name_lw = _coconut_match_temp_13[2]  #104 (line in Coconut source)
                        _coconut_match_set_name_far = _coconut_match_temp_13[4]  #104 (line in Coconut source)
                        _coconut_match_set_name_near = _coconut_match_temp_13[5]  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_match_check_0:  #104 (line in Coconut source)
                x = _coconut_match_set_name_x  #104 (line in Coconut source)
                w = _coconut_match_set_name_w  #104 (line in Coconut source)
                left = _coconut_match_set_name_left  #104 (line in Coconut source)
                lx = _coconut_match_set_name_lx  #104 (line in Coconut source)
                lw = _coconut_match_set_name_lw  #104 (line in Coconut source)
                far = _coconut_match_set_name_far  #104 (line in Coconut source)
                near = _coconut_match_set_name_near  #104 (line in Coconut source)
                right = _coconut_match_set_name_right  #104 (line in Coconut source)
                if left.size > 3 * _size(right):  #109 (line in Coconut source)

                    if (_coconut.isinstance)(near, _Nil) or near.size < 2 * _size(far):  #112 (line in Coconut source)
                        return _coconut_tail_call_of(_node)(lx, lw, far, _node(x, w, near, right))  #111 (line in Coconut source)
                    return _coconut_tail_call_of(_node)(  #113 (line in Coconut source)
                            near.center,  #114 (line in Coconut source)
                            near.weight,  #115 (line in Coconut source)
                            _node(lx, lw, far, near.left),  #116 (line in Coconut source)
                            _node(x, w, near.right, right))  #117 (line in Coconut source)
                else:  #109 (line in Coconut source)
                    _coconut_match_check_0 = False  #104 (line in Coconut source)

        if not _coconut_match_check_0:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #120 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("w" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("left" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("right" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #120 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("w")  #120 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("left")  #120 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("right")  #120 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #120 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_15  #120 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_16  #120 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_match_temp_17  #120 (line in Coconut source)
                if not _coconut_match_kwargs:  #120 (line in Coconut source)
                    _coconut_match_check_0 = True  #120 (line in Coconut source)
            if _coconut_match_check_0:  #120 (line in Coconut source)
                x = _coconut_match_set_name_x  #120 (line in Coconut source)
                w = _coconut_match_set_name_w  #120 (line in Coconut source)
                left = _coconut_match_set_name_left  #120 (line in Coconut source)
                right = _coconut_match_set_name_right  #120 (line in Coconut source)

                return _coconut_tail_call_of(_node)(x, w, left, right)  #120 (line in Coconut source)



        if _coconut_match_check_0 is False:  #80 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _balanced', _coconut_match_args, _coconut_match_kwargs)  #80 (line in Coconut source)




def _centroids(tree: _Tree) -> T.Iterator[Centroid]:  #123 (line in Coconut source)
    if (_coconut.isinstance)(tree, _Node):  #124 (line in Coconut source)
        yield from _centroids(tree.left)  #125 (line in Coconut source)
        yield (tree.center, tree.weight)  #126 (line in Coconut source)
        yield from _centroids(tree.right)  #127 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_centroids)  #123 (line in Coconut source)


if TYPE_CHECKING:  #130 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    def _lowest(tree: _Tree) -> Mean:  #130 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #130 (line in Coconut source)
            if _coconut.isinstance(tree, _Nil) or _coconut.isinstance(tree, _Node):  #130 (line in Coconut source)
                pass  #130 (line in Coconut source)
            else:  #130 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #130 (line in Coconut source)
        if _coconut.isinstance(tree, _Nil):  #132 (line in Coconut source)
            return _math.inf  #132 (line in Coconut source)
        if _coconut.isinstance(tree, _Node) and _coconut.isinstance(tree.left, _Nil) and _coconut.bool():  #133 (line in Coconut source)
            x = tree.center  #133 (line in Coconut source)
            return x  #133 (line in Coconut source)
        if _coconut.isinstance(tree, _Node):  #134 (line in Coconut source)
            left = _coconut_sentinel  #134 (line in Coconut source)
            return _lowest(left)  #134 (line in Coconut source)


        raise _coconut.NotImplementedError  #130 (line in Coconut source)
else:  #130 (line in Coconut source)
    @_coconut_tco  #130 (line in Coconut source)
    @_coconut_match_params('1 tree', {"tree": '_Tree', "return": 'Mean'})  #130 (line in Coconut source)
    def _lowest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #130 (line in Coconut source)

        while True:  #130 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #130 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #130 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #130 (line in Coconut source)
            if not _coconut_match_check_1:  #132 (line in Coconut source)
                if _coconut_match_args_len == 1:  #132 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #132 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, _Nil):  #132 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is _Nil and _coconut.len(_coconut_match_temp_18) == 0 else _coconut_match_data_fields(_coconut_match_temp_18, _Nil, '_Nil', 0)  #132 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #132 (line in Coconut source)
                            if not _coconut_match_kwargs:  #132 (line in Coconut source)
                                _coconut_match_check_1 = True  #132 (line in Coconut source)
                if _coconut_match_check_1:  #132 (line in Coconut source)

                    return _math.inf  #132 (line in Coconut source)

            if not _coconut_match_check_1:  #133 (line in Coconut source)
                if not TYPE_CHECKING:  #133 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], _Node)) if _coconut_match_args_len == 1 else False  #133 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #133 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #133 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_args[0]  #133 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_20, _Node)):  #133 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is _Node and _coconut.len(_coconut_match_temp_20) == 6 else _coconut_match_data_fields(_coconut_match_temp_20, _Node, '_Node', 6)  #133 (line in Coconut source)
                            if _coconut_match_temp_21 is not None:  #133 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_21[1]  #133 (line in Coconut source)
                                _coconut_match_temp_22 = _coconut_match_temp_21[4]  #133 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_22, _Nil):  #133 (line in Coconut source)
                                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is _Nil and _coconut.len(_coconut_match_temp_22) == 0 else _coconut_match_data_fields(_coconut_match_temp_22, _Nil, '_Nil', 0)  #133 (line in Coconut source)
                                    if _coconut_match_temp_23 is not None:  #133 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                                            _coconut_match_check_1 = True  #133 (line in Coconut source)
                    if _coconut_match_check_1:  #133 (line in Coconut source)
                        x = _coconut_match_set_name_x  #133 (line in Coconut source)

                        return x  #133 (line in Coconut source)

            if not _coconut_match_check_1:  #134 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #134 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #134 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_args[0]  #134 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_24, _Node)):  #134 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is _Node and _coconut.len(_coconut_match_temp_24) == 6 else _coconut_match_data_fields(_coconut_match_temp_24, _Node, '_Node', 6)  #134 (line in Coconut source)
                            if _coconut_match_temp_25 is not None:  #134 (line in Coconut source)
                                _coconut_match_set_name_left = _coconut_match_temp_25[4]  #134 (line in Coconut source)
                                if not _coconut_match_kwargs:  #134 (line in Coconut source)
                                    _coconut_match_check_1 = True  #134 (line in Coconut source)
                    if _coconut_match_check_1:  #134 (line in Coconut source)
                        left = _coconut_match_set_name_left  #134 (line in Coconut source)

                        try:  #134 (line in Coconut source)
                            _coconut_tre_check_0 = _lowest is _coconut_recursive_func_0  #134 (line in Coconut source)
                        except _coconut.NameError:  #134 (line in Coconut source)
                            _coconut_tre_check_0 = False  #134 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #134 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (left,), {}  #134 (line in Coconut source)
                            continue  #134 (line in Coconut source)
                        else:  #134 (line in Coconut source)
                            return _coconut_tail_call_of(_lowest)(left)  #134 (line in Coconut source)




            if _coconut_match_check_1 is False:  #130 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _lowest', _coconut_match_args, _coconut_match_kwargs)  #130 (line in Coconut source)
            return None  #130 (line in Coconut source)

    _coconut_recursive_func_0 = _lowest  #130 (line in Coconut source)



if TYPE_CHECKING:  #137 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    def _highest(tree: _Tree) -> Mean:  #137 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #137 (line in Coconut source)
            if _coconut.isinstance(tree, _Nil) or _coconut.isinstance(tree, _Node):  #137 (line in Coconut source)
                pass  #137 (line in Coconut source)
            else:  #137 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #137 (line in Coconut source)
        if _coconut.isinstance(tree, _Nil):  #139 (line in Coconut source)
            return -_math.inf  #139 (line in Coconut source)
        if _coconut.isinstance(tree, _Node) and _coconut.isinstance(tree.right, _Nil) and _coconut.bool():  #140 (line in Coconut source)
            x = tree.center  #140 (line in Coconut source)
            return x  #140 (line in Coconut source)
        if _coconut.isinstance(tree, _Node):  #141 (line in Coconut source)
            right = _coconut_sentinel  #141 (line in Coconut source)
            return _highest(right)  #141 (line in Coconut source)


        raise _coconut.NotImplementedError  #137 (line in Coconut source)
else:  #137 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    @_coconut_match_params('1 tree', {"tree": '_Tree', "return": 'Mean'})  #137 (line in Coconut source)
    def _highest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #137 (line in Coconut source)

        while True:  #137 (line in Coconut source)
            _coconut_match_check_2 = False  # type: _coconut.bool  #137 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #137 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #137 (line in Coconut source)
            if not _coconut_match_check_2:  #139 (line in Coconut source)
                if _coconut_match_args_len == 1:  #139 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #139 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, _Nil):  #139 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is _Nil and _coconut.len(_coconut_match_temp_26) == 0 else _coconut_match_data_fields(_coconut_match_temp_26, _Nil, '_Nil', 0)  #139 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #139 (line in Coconut source)
                            if not _coconut_match_kwargs:  #139 (line in Coconut source)
                                _coconut_match_check_2 = True  #139 (line in Coconut source)
                if _coconut_match_check_2:  #139 (line in Coconut source)

                    return -_math.inf  #139 (line in Coconut source)

            if not _coconut_match_check_2:  #140 (line in Coconut source)
                if not TYPE_CHECKING:  #140 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], _Node)) if _coconut_match_args_len == 1 else False  #140 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #140 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #140 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_args[0]  #140 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_28, _Node)):  #140 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is _Node and _coconut.len(_coconut_match_temp_28) == 6 else _coconut_match_data_fields(_coconut_match_temp_28, _Node, '_Node', 6)  #140 (line in Coconut source)
                            if _coconut_match_temp_29 is not None:  #140 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_29[1]  #140 (line in Coconut source)
                                _coconut_match_temp_30 = _coconut_match_temp_29[5]  #140 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_30, _Nil):  #140 (line in Coconut source)
                                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is _Nil and _coconut.len(_coconut_match_temp_30) == 0 else _coconut_match_data_fields(_coconut_match_temp_30, _Nil, '_Nil', 0)  #140 (line in Coconut source)
                                    if _coconut_match_temp_31 is not None:  #140 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                                            _coconut_match_check_2 = True  #140 (line in Coconut source)
                    if _coconut_match_check_2:  #140 (line in Coconut source)
                        x = _coconut_match_set_name_x  #140 (line in Coconut source)

                        return x  #140 (line in Coconut source)

            if not _coconut_match_check_2:  #141 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #141 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #141 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_args[0]  #141 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_32, _Node)):  #141 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is _Node and _coconut.len(_coconut_match_temp_32) == 6 else _coconut_match_data_fields(_coconut_match_temp_32, _Node, '_Node', 6)  #141 (line in Coconut source)
                            if _coconut_match_temp_33 is not None:  #141 (line in Coconut source)
                                _coconut_match_set_name_right = _coconut_match_temp_33[5]  #141 (line in Coconut source)
                                if not _coconut_match_kwargs:  #141 (line in Coconut source)
                                    _coconut_match_check_2 = True  #141 (line in Coconut source)
                    if _coconut_match_check_2:  #141 (line in Coconut source)
                        right = _coconut_match_set_name_right  #141 (line in Coconut source)

                        try:  #141 (line in Coconut source)
                            _coconut_tre_check_0 = _highest is _coconut_recursive_func_1  #141 (line in Coconut source)
                        except _coconut.NameError:  #141 (line in Coconut source)
                            _coconut_tre_check_0 = False  #141 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #141 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (right,), {}  #141 (line in Coconut source)
                            continue  #141 (line in Coconut source)
                        else:  #141 (line in Coconut source)
                            return _coconut_tail_call_of(_highest)(right)  #141 (line in Coconut source)




            if _coconut_match_check_2 is False:  #137 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _highest', _coconut_match_args, _coconut_match_kwargs)  #137 (line in Coconut source)
            return None  #137 (line in Coconut source)

    _coconut_recursive_func_1 = _highest  #137 (line in Coconut source)



def _threshold(n: Weight, before: Weight, w: Weight, compression: float) -> Weight:  #144 (line in Coconut source)
    """
    How much a centroid can have, if it has w after that much out of n: a lot in the
    middle, and little at the ends.
    """  #148 (line in Coconut source)
    _coconut_where_q_0 = (w / 2 + before) / n  #150 (line in Coconut source)


    return 4 * n * _coconut_where_q_0 * (1 - _coconut_where_q_0) / compression  #149 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_threshold)  #144 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def _insert(compression: int, tree: _Tree, centroid: Centroid) -> _Tree:  #153 (line in Coconut source)
    """tree with a centroid, which might become a part of those that are there."""  #154 (line in Coconut source)
    return _coconut_tail_call_of(_into)(  #155 (line in Coconut source)
        _total(tree) + centroid[1],  #156 (line in Coconut source)
        compression,  #157 (line in Coconut source)
        0.0,  #158 (line in Coconut source)
        False,  #159 (line in Coconut source)
        tree,  #160 (line in Coconut source)
        centroid[0],  #161 (line in Coconut source)
        centroid[1])  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_insert)  #153 (line in Coconut source)


if TYPE_CHECKING:  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    def _into(n: Weight, compression: int, before: Weight, whole: bool, tree: _Tree, x: Mean, w: Weight) -> _Tree:  #166 (line in Coconut source)
        """
    A part of the tree, with this much before it. Once a centroid has been split up, the
    rest of it isn't, so everything goes in.
    """  #166 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #166 (line in Coconut source)
            if _coconut.isinstance(tree, _Nil) or _coconut.isinstance(tree, _Node):  #166 (line in Coconut source)
                pass  #166 (line in Coconut source)
            else:  #166 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #166 (line in Coconut source)
        if _coconut.isinstance(tree, _Nil):  #180 (line in Coconut source)
            return _Node(1, x, w, w, _Nil(), _Nil())  #180 (line in Coconut source)
        if _coconut.isinstance(tree, _Node):  #186 (line in Coconut source)
            n_there = tree.size  #186 (line in Coconut source)
            center = tree.center  #186 (line in Coconut source)
            weight = tree.weight  #186 (line in Coconut source)
            total = tree.total  #186 (line in Coconut source)
            left = tree.left  #186 (line in Coconut source)
            right = tree.right  #186 (line in Coconut source)
            if x == center:  #190 (line in Coconut source)
                return _Node(n_there, center, weight + w, total + w, left, right)  #191 (line in Coconut source)
            is_lower = x < center  #192 (line in Coconut source)
            side = left if is_lower else right  #193 (line in Coconut source)
            here = before + _total(left)  #194 (line in Coconut source)
            limit = _threshold(n, here, weight, compression)  #195 (line in Coconut source)

            @_coconut_tco  #197 (line in Coconut source)
            def deeper(x0: Mean, w0: Weight, w1: Weight, all_of_it: bool) -> _Tree:  #197 (line in Coconut source)
                """This centroid as (x0, w0), and w1 of the new one next to it."""  #198 (line in Coconut source)
                if is_lower:  #199 (line in Coconut source)
                    return _coconut_tail_call_of(_balanced)(  #199 (line in Coconut source)
                        x0,  #200 (line in Coconut source)
                        w0,  #201 (line in Coconut source)
                        _into(n, compression, before, all_of_it, left, x, w1),  #202 (line in Coconut source)
                        right)  #203 (line in Coconut source)
                return _coconut_tail_call_of(_balanced)(  #199 (line in Coconut source)
                    x0,  #205 (line in Coconut source)
                    w0,  #206 (line in Coconut source)
                    left,  #207 (line in Coconut source)
                    _into(n, compression, here + w0, all_of_it, right, x, w1))  #208 (line in Coconut source)

            if not TYPE_CHECKING: _coconut_lazy_annotate_def(deeper, None, lambda: {"Mean": lambda: Mean, "Weight": lambda: Weight, "bool": lambda: bool, "_Tree": lambda: _Tree})  #197 (line in Coconut source)


            neighbor = _highest(left) if is_lower else _lowest(right)  #211 (line in Coconut source)
            is_nearest = (_coconut.isinstance)(side, _Nil) or (  #212 (line in Coconut source)
                (neighbor < x < center or center < x < neighbor)  #213 (line in Coconut source)
                and abs(x - center) < abs(x - neighbor))  #214 (line in Coconut source)
            if limit <= weight or whole or not is_nearest:  #216 (line in Coconut source)
                return deeper(center, weight, w, whole)  #217 (line in Coconut source)
            added = min(w, limit - weight)  #218 (line in Coconut source)
            x1, w1 = _combined((center, weight), (x, added))  #219 (line in Coconut source)
            return (  #220 (line in Coconut source)
                _Node(n_there, x1, w1, total + w, left, right)  #221 (line in Coconut source)
                if added == w  #222 (line in Coconut source)
                else deeper(x1, w1, w - added, True))  #223 (line in Coconut source)


        raise _coconut.NotImplementedError  #166 (line in Coconut source)
else:  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    @_coconut_match_params('5 n, compression, before, whole, tree, x, w', {"n": 'Weight', "compression": 'int', "before": 'Weight', "whole": 'bool', "tree": '_Tree', "x": 'Mean', "w": 'Weight', "return": '_Tree'})  #166 (line in Coconut source)
    def _into(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #166 (line in Coconut source)
        """
    A part of the tree, with this much before it. Once a centroid has been split up, the
    rest of it isn't, so everything goes in.
    """  #166 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #166 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #166 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #166 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #166 (line in Coconut source)
        if not _coconut_match_check_3:  #180 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #180 (line in Coconut source)
            if _coconut_match_args_len == 7 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 7) and ((_coconut_match_args_len > 5) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 6) != ("w" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[4]  #180 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("x")  #180 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[6] if _coconut_match_args_len > 6 else _coconut_match_kwargs.pop("w")  #180 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, _Nil):  #180 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is _Nil and _coconut.len(_coconut_match_temp_34) == 0 else _coconut_match_data_fields(_coconut_match_temp_34, _Nil, '_Nil', 0)  #180 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_35  #180 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_36  #180 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #180 (line in Coconut source)
                        if not _coconut_match_kwargs:  #180 (line in Coconut source)
                            _coconut_match_check_3 = True  #180 (line in Coconut source)
            if _coconut_match_check_3:  #180 (line in Coconut source)
                x = _coconut_match_set_name_x  #180 (line in Coconut source)
                w = _coconut_match_set_name_w  #180 (line in Coconut source)

                return _Node(1, x, w, w, _Nil(), _Nil())  #180 (line in Coconut source)

        if not _coconut_match_check_3:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #181 (line in Coconut source)
            if _coconut_match_args_len == 7 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 7) and ("n" not in _coconut_match_kwargs) and ("compression" not in _coconut_match_kwargs) and ("before" not in _coconut_match_kwargs) and ("whole" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 6) != ("w" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #181 (line in Coconut source)
                _coconut_match_set_name_compression = _coconut_match_args[1]  #181 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_args[2]  #181 (line in Coconut source)
                _coconut_match_set_name_whole = _coconut_match_args[3]  #181 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[4]  #181 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("x")  #181 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[6] if _coconut_match_args_len > 6 else _coconut_match_kwargs.pop("w")  #181 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, _Node):  #181 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is _Node and _coconut.len(_coconut_match_temp_38) == 6 else _coconut_match_data_fields(_coconut_match_temp_38, _Node, '_Node', 6)  #181 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_39  #181 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_40  #181 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #181 (line in Coconut source)
                        _coconut_match_set_name_n_there = _coconut_match_temp_41[0]  #181 (line in Coconut source)
                        _coconut_match_set_name_center = _coconut_match_temp_41[1]  #181 (line in Coconut source)
                        _coconut_match_set_name_weight = _coconut_match_temp_41[2]  #181 (line in Coconut source)
                        _coconut_match_set_name_total = _coconut_match_temp_41[3]  #181 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_41[4]  #181 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_41[5]  #181 (line in Coconut source)
                        if not _coconut_match_kwargs:  #181 (line in Coconut source)
                            _coconut_match_check_3 = True  #181 (line in Coconut source)
            if _coconut_match_check_3:  #181 (line in Coconut source)
                n = _coconut_match_set_name_n  #181 (line in Coconut source)
                compression = _coconut_match_set_name_compression  #181 (line in Coconut source)
                before = _coconut_match_set_name_before  #181 (line in Coconut source)
                whole = _coconut_match_set_name_whole  #181 (line in Coconut source)
                n_there = _coconut_match_set_name_n_there  #181 (line in Coconut source)
                center = _coconut_match_set_name_center  #181 (line in Coconut source)
                weight = _coconut_match_set_name_weight  #181 (line in Coconut source)
                total = _coconut_match_set_name_total  #181 (line in Coconut source)
                left = _coconut_match_set_name_left  #181 (line in Coconut source)
                right = _coconut_match_set_name_right  #181 (line in Coconut source)
                x = _coconut_match_set_name_x  #181 (line in Coconut source)
                w = _coconut_match_set_name_w  #181 (line in Coconut source)

                if x == center:  #190 (line in Coconut source)
                    return _Node(n_there, center, weight + w, total + w, left, right)  #191 (line in Coconut source)
                is_lower = x < center  #192 (line in Coconut source)
                side = left if is_lower else right  #193 (line in Coconut source)
                here = before + _total(left)  #194 (line in Coconut source)
                limit = _threshold(n, here, weight, compression)  #195 (line in Coconut source)

                @_coconut_tco  #197 (line in Coconut source)
                def deeper(x0: Mean, w0: Weight, w1: Weight, all_of_it: bool) -> _Tree:  #197 (line in Coconut source)
                    """This centroid as (x0, w0), and w1 of the new one next to it."""  #198 (line in Coconut source)
                    if is_lower:  #199 (line in Coconut source)
                        return _coconut_tail_call_of(_balanced)(  #199 (line in Coconut source)
                            x0,  #200 (line in Coconut source)
                            w0,  #201 (line in Coconut source)
                            _into(n, compression, before, all_of_it, left, x, w1),  #202 (line in Coconut source)
                            right)  #203 (line in Coconut source)
                    return _coconut_tail_call_of(_balanced)(  #204 (line in Coconut source)
                        x0,  #205 (line in Coconut source)
                        w0,  #206 (line in Coconut source)
                        left,  #207 (line in Coconut source)
                        _into(n, compression, here + w0, all_of_it, right, x, w1))  #208 (line in Coconut source)

                if not TYPE_CHECKING: _coconut_lazy_annotate_def(deeper, None, lambda: {"Mean": lambda: Mean, "Weight": lambda: Weight, "bool": lambda: bool, "_Tree": lambda: _Tree})  #197 (line in Coconut source)


                neighbor = _highest(left) if is_lower else _lowest(right)  #211 (line in Coconut source)
                is_nearest = (_coconut.isinstance)(side, _Nil) or (  #212 (line in Coconut source)
                    (neighbor < x < center or center < x < neighbor)  #213 (line in Coconut source)
                    and abs(x - center) < abs(x - neighbor))  #214 (line in Coconut source)
                if limit <= weight or whole or not is_nearest:  #216 (line in Coconut source)
                    return _coconut_tail_call_of(deeper)(center, weight, w, whole)  #217 (line in Coconut source)
                added = min(w, limit - weight)  #218 (line in Coconut source)
                x1, w1 = _combined((center, weight), (x, added))  #219 (line in Coconut source)
                if added == w:  #222 (line in Coconut source)
                    return _Node(n_there, x1, w1, total + w, left, right)  #221 (line in Coconut source)
                return _coconut_tail_call_of(deeper)(x1, w1, w - added, True)  #223 (line in Coconut source)



        if _coconut_match_check_3 is False:  #166 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _into', _coconut_match_args, _coconut_match_kwargs)  #166 (line in Coconut source)




def _merged(compression: int, a: _Tree, b: _Tree) -> _Tree:  #227 (line in Coconut source)
    """The centroids of the smaller one in the other."""  #228 (line in Coconut source)
    _coconut_where_small_0, _coconut_where_big_0 = (a, b) if _size(a) < _size(b) else (b, a)  #230 (line in Coconut source)


    return reduce(_coconut_partial(_insert, compression), _centroids(_coconut_where_small_0), _coconut_where_big_0)  #229 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merged)  #227 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def _compressed(compression: int, tree: _Tree) -> _Tree:  #233 (line in Coconut source)
    if _size(tree) > max(25 * compression, 1000):  #235 (line in Coconut source)
        return _coconut_tail_call_of(_recompressed)(compression, tree)  #234 (line in Coconut source)
    return tree  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compressed)  #233 (line in Coconut source)


def _recompressed(compression: int, tree: _Tree) -> _Tree:  #240 (line in Coconut source)
    """Puts the centroids in again, starting from those with the least room."""  #241 (line in Coconut source)
    _coconut_where_centroids_0 = list(_centroids(tree))  #247 (line in Coconut source)
    _coconut_where_befores_0 = scan(lambda acc, c: acc + c[1], _coconut_where_centroids_0, 0.0)  #248 (line in Coconut source)
    _coconut_where_rooms_0 = {  #249 (line in Coconut source)
        c: _threshold(_total(tree), before, c[1], compression) - c[1]  #250 (line in Coconut source)
        for c, before in zip(_coconut_where_centroids_0, _coconut_where_befores_0)}  #251 (line in Coconut source)


    # Digests:


    return reduce(  #242 (line in Coconut source)
        _coconut_partial(_insert, compression),  #243 (line in Coconut source)
        sorted(_coconut_where_centroids_0, key=lambda c: _coconut_where_rooms_0[c]),  #244 (line in Coconut source)
        _Nil())  #245 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_recompressed)  #240 (line in Coconut source)


def emptyTDigest(compression: int) -> TDigest:  #258 (line in Coconut source)
    """
    emptyTDigest :: TDigest comp
    """  #261 (line in Coconut source)
    return TDigest(compression)  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emptyTDigest)  #258 (line in Coconut source)


def tdigest(compression: int, xs: _coconut.typing.Iterable[float]) -> TDigest:  #265 (line in Coconut source)
    """
    tdigest :: (Foldable f, KnownNat comp) => f Double -> TDigest comp
    -- tdigest(25, [1, 2, 3]) |> median is Just(2.0)
    """  #269 (line in Coconut source)
    return TDigest(  #270 (line in Coconut source)
        compression,  #271 (line in Coconut source)
        reduce(  #272 (line in Coconut source)
            lambda tree, chunk: _compressed(  #273 (line in Coconut source)
                compression,  #274 (line in Coconut source)
                reduce(_coconut_partial(_insert, compression), [(float(x), 1.0) for x in chunk], tree)),  #275 (line in Coconut source)
            groupsof(1000, toList(xs)),  #277 (line in Coconut source)
            _Nil()))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tdigest)  #265 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def singleton(compression: int, x: float) -> TDigest:  #283 (line in Coconut source)
    """singleton :: KnownNat comp => Double -> TDigest comp"""  #284 (line in Coconut source)
    return _coconut_tail_call_of(insert)(x, TDigest(compression))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #283 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def insert(x: float, td: TDigest) -> TDigest:  #288 (line in Coconut source)
    """
    insert :: KnownNat comp => Double -> TDigest comp -> TDigest comp
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(compress)(insert_(x, td))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #288 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def insert_(x: float, td: TDigest) -> TDigest:  #295 (line in Coconut source)
    """
    insert' :: KnownNat comp => Double -> TDigest comp -> TDigest comp
    -- without compressing it, however much there is
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(td._replace)(tree=_insert(td.compression, td.tree, (float(x), 1.0)))  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert_)  #295 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def compress(td: TDigest) -> TDigest:  #303 (line in Coconut source)
    """
    compress :: KnownNat comp => TDigest comp -> TDigest comp
    -- if there's a lot
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(td._replace)(tree=_compressed(td.compression, td.tree))  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compress)  #303 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def forceCompress(td: TDigest) -> TDigest:  #311 (line in Coconut source)
    """forceCompress :: KnownNat comp => TDigest comp -> TDigest comp"""  #312 (line in Coconut source)
    return _coconut_tail_call_of(td._replace)(tree=_recompressed(td.compression, td.tree))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forceCompress)  #311 (line in Coconut source)


def getCentroids(td: TDigest) -> T.List[Centroid]:  #316 (line in Coconut source)
    """
    getCentroids :: TDigest comp -> [Centroid]
    -- in order
    """  #320 (line in Coconut source)
    return list(_centroids(td.tree))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCentroids)  #316 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def totalWeight(td: TDigest) -> Weight:  #324 (line in Coconut source)
    """
    totalWeight :: TDigest comp -> Weight
    -- how many numbers there are
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of(_total)(td.tree)  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(totalWeight)  #324 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def size(td: TDigest) -> int:  #332 (line in Coconut source)
    """
    size :: TDigest comp -> Int
    -- how many centroids there are
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of(_size)(td.tree)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #332 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def minimumValue(td: TDigest) -> Mean:  #340 (line in Coconut source)
    """
    minimumValue :: TDigest comp -> Mean
    -- the lowest centroid's mean, or infinity
    """  #344 (line in Coconut source)
    return _coconut_tail_call_of(_lowest)(td.tree)  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumValue)  #340 (line in Coconut source)


@_coconut_tco  #348 (line in Coconut source)
def maximumValue(td: TDigest) -> Mean:  #348 (line in Coconut source)
    """maximumValue :: TDigest comp -> Mean"""  #349 (line in Coconut source)
    return _coconut_tail_call_of(_highest)(td.tree)  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumValue)  #348 (line in Coconut source)


def valid(td: TDigest) -> bool:  #353 (line in Coconut source)
    """valid :: TDigest comp -> Bool"""  #354 (line in Coconut source)
    return (isinstance)(validate(td), Right)  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valid)  #353 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def validate(td: TDigest) -> Either[str, TDigest]:  #358 (line in Coconut source)
    """validate :: TDigest comp -> Either String (TDigest comp)"""  #359 (line in Coconut source)
    _coconut_where_problem_0 = _problem(td.tree)  #361 (line in Coconut source)


    if _coconut_where_problem_0 is None:  #360 (line in Coconut source)
        return _coconut_tail_call_of(Right)(td)  #360 (line in Coconut source)
    return _coconut_tail_call_of(Left)(_coconut_where_problem_0)  #360 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(validate)  #358 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def _problem(tree: _Tree) -> _coconut.typing.Optional[str]:  #364 (line in Coconut source)
    while True:  #364 (line in Coconut source)
        if (_coconut.isinstance)(tree, _Nil):  #365 (line in Coconut source)
            return None  #366 (line in Coconut source)
        left, right = tree.left, tree.right  #367 (line in Coconut source)
        sizes = _size(left), _size(right)  #368 (line in Coconut source)
        total = tree.weight + _total(left) + _total(right)  #369 (line in Coconut source)
        if tree.size != sum(sizes) + 1:  #372 (line in Coconut source)
            return "invalid sizes"  #371 (line in Coconut source)
        if abs(tree.total - total) >= 1e-6:  #374 (line in Coconut source)
            return "invalid weights"  #373 (line in Coconut source)
        if not _highest(left) < tree.center < _lowest(right):  #376 (line in Coconut source)
            return "invalid ordering"  #375 (line in Coconut source)
        if max(sizes) > max(1, 3 * min(sizes)):  #378 (line in Coconut source)
            return "tree is ill-balanced"  #377 (line in Coconut source)
        if TYPE_CHECKING:  #370 (line in Coconut source)
            return _problem(left) or _problem(right)  #379 (line in Coconut source)
        else:  #379 (line in Coconut source)
            _coconut_tail_operand_0 = _problem(left)  #379 (line in Coconut source)
            if _coconut_tail_operand_0:  #379 (line in Coconut source)
                return _coconut_tail_operand_0  #379 (line in Coconut source)
            try:  #379 (line in Coconut source)
                _coconut_tre_check_0 = _problem is _coconut_recursive_func_2  #379 (line in Coconut source)
            except _coconut.NameError:  #379 (line in Coconut source)
                _coconut_tre_check_0 = False  #379 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #379 (line in Coconut source)
                (tree,) = (right,)  #379 (line in Coconut source)
                continue  #379 (line in Coconut source)
            else:  #379 (line in Coconut source)
                return _coconut_tail_call_of(_problem)(right)  #379 (line in Coconut source)
        return None  #364 (line in Coconut source)


_coconut_recursive_func_2 = _problem  #364 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_problem)  #364 (line in Coconut source)


@_coconut_tco  #383 (line in Coconut source)
def debugPrint(td: TDigest) -> IO[Unit]:  #383 (line in Coconut source)
    """
    debugPrint :: TDigest comp -> IO ()
    -- the tree, from left to right
    """  #387 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(_drawn(0, td.tree))  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(debugPrint)  #383 (line in Coconut source)


if TYPE_CHECKING:  #391 (line in Coconut source)
    def _drawn(depth: int, tree: _Tree) -> str:  #391 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #391 (line in Coconut source)
            if _coconut.isinstance(tree, _Nil) or _coconut.isinstance(tree, _Node):  #391 (line in Coconut source)
                pass  #391 (line in Coconut source)
            else:  #391 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #391 (line in Coconut source)
        if _coconut.isinstance(tree, _Nil):  #393 (line in Coconut source)
            return "   " * depth + "Nil\n"  #393 (line in Coconut source)
        if _coconut.isinstance(tree, _Node):  #394 (line in Coconut source)
            n_there = tree.size  #394 (line in Coconut source)
            center = tree.center  #394 (line in Coconut source)
            weight = tree.weight  #394 (line in Coconut source)
            total = tree.total  #394 (line in Coconut source)
            left = tree.left  #394 (line in Coconut source)
            right = tree.right  #394 (line in Coconut source)
            return (_drawn(depth + 1, left)  #395 (line in Coconut source)
                + "   " * depth  #396 (line in Coconut source)
                + f"Node {(n_there, center, weight, total)}\n"  #397 (line in Coconut source)
                + _drawn(depth + 1, right))  #398 (line in Coconut source)


        raise _coconut.NotImplementedError  #391 (line in Coconut source)
else:  #391 (line in Coconut source)
    @_coconut_match_params('2 depth, tree', {"depth": 'int', "tree": '_Tree', "return": 'str'})  #391 (line in Coconut source)
    def _drawn(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #391 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #391 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #391 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #391 (line in Coconut source)
        if not _coconut_match_check_4:  #393 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("depth" not in _coconut_match_kwargs):  #393 (line in Coconut source)
                _coconut_match_set_name_depth = _coconut_match_args[0]  #393 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1]  #393 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, _Nil):  #393 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is _Nil and _coconut.len(_coconut_match_temp_42) == 0 else _coconut_match_data_fields(_coconut_match_temp_42, _Nil, '_Nil', 0)  #393 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #393 (line in Coconut source)
                        if not _coconut_match_kwargs:  #393 (line in Coconut source)
                            _coconut_match_check_4 = True  #393 (line in Coconut source)
            if _coconut_match_check_4:  #393 (line in Coconut source)
                depth = _coconut_match_set_name_depth  #393 (line in Coconut source)

                return "   " * depth + "Nil\n"  #393 (line in Coconut source)

        if not _coconut_match_check_4:  #394 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("depth" not in _coconut_match_kwargs):  #394 (line in Coconut source)
                _coconut_match_set_name_depth = _coconut_match_args[0]  #394 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1]  #394 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, _Node):  #394 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is _Node and _coconut.len(_coconut_match_temp_44) == 6 else _coconut_match_data_fields(_coconut_match_temp_44, _Node, '_Node', 6)  #394 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #394 (line in Coconut source)
                        _coconut_match_set_name_n_there = _coconut_match_temp_45[0]  #394 (line in Coconut source)
                        _coconut_match_set_name_center = _coconut_match_temp_45[1]  #394 (line in Coconut source)
                        _coconut_match_set_name_weight = _coconut_match_temp_45[2]  #394 (line in Coconut source)
                        _coconut_match_set_name_total = _coconut_match_temp_45[3]  #394 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_45[4]  #394 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_45[5]  #394 (line in Coconut source)
                        if not _coconut_match_kwargs:  #394 (line in Coconut source)
                            _coconut_match_check_4 = True  #394 (line in Coconut source)
            if _coconut_match_check_4:  #394 (line in Coconut source)
                depth = _coconut_match_set_name_depth  #394 (line in Coconut source)
                n_there = _coconut_match_set_name_n_there  #394 (line in Coconut source)
                center = _coconut_match_set_name_center  #394 (line in Coconut source)
                weight = _coconut_match_set_name_weight  #394 (line in Coconut source)
                total = _coconut_match_set_name_total  #394 (line in Coconut source)
                left = _coconut_match_set_name_left  #394 (line in Coconut source)
                right = _coconut_match_set_name_right  #394 (line in Coconut source)

                return (_drawn(depth + 1, left)  #395 (line in Coconut source)
                    + "   " * depth  #396 (line in Coconut source)
                    + f"Node {(n_there, center, weight, total)}\n"  #397 (line in Coconut source)
                    + _drawn(depth + 1, right))  #398 (line in Coconut source)



        if _coconut_match_check_4 is False:  #391 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _drawn', _coconut_match_args, _coconut_match_kwargs)  #391 (line in Coconut source)




__all__ = [  #402 (line in Coconut source)
    "TDigest",  #403 (line in Coconut source)
    "emptyTDigest",  #404 (line in Coconut source)
    "tdigest",  #405 (line in Coconut source)
    "singleton",  #406 (line in Coconut source)
    "insert",  #407 (line in Coconut source)
    "insert_",  #408 (line in Coconut source)
    "compress",  #409 (line in Coconut source)
    "forceCompress",  #410 (line in Coconut source)
    "getCentroids",  #411 (line in Coconut source)
    "totalWeight",  #412 (line in Coconut source)
    "minimumValue",  #413 (line in Coconut source)
    "maximumValue",  #414 (line in Coconut source)
    "median",  #415 (line in Coconut source)
    "quantile",  #416 (line in Coconut source)
    "mean",  #417 (line in Coconut source)
    "variance",  #418 (line in Coconut source)
    "stddev",  #419 (line in Coconut source)
    "cdf",  #420 (line in Coconut source)
    "icdf",  #421 (line in Coconut source)
    "size",  #422 (line in Coconut source)
    "valid",  #423 (line in Coconut source)
    "validate",  #424 (line in Coconut source)
    "debugPrint"]  #425 (line in Coconut source)
