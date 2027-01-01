#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa4c0bc4c

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Algebra/Graph/Relation/Transitive.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Graph.Relation.Transitive (from the algebraic-graphs package):
transitive relations, where x is related to z if it's related to a y that's related to z:

    fromRelation(path([1, 2, 3])) == fromRelation(clique([1, 2, 3]))

They're made by fromRelation, or by the functions of Algebra.Graph.Class, and
put together as every type of graph is.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.show import showsPrec  #13 (line in Coconut source)
from prelude.Algebra.Graph.Internal import Algebraic  #14 (line in Coconut source)
from prelude.Algebra.Graph.Internal import ordered  #14 (line in Coconut source)
from prelude.Algebra.Graph.Relation import Relation  #15 (line in Coconut source)
from prelude.Algebra.Graph.Relation import empty  #15 (line in Coconut source)
from prelude.Algebra.Graph.Relation import vertex  #15 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import connect  #16 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import overlay  #16 (line in Coconut source)
from prelude.Algebra.Graph.AdjacencyMap import transitiveClosure  #16 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #20 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    class _coconut_data_fields_TransitiveRelation(_coconut.typing.Tuple['Relation[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #20 (line in Coconut source)
        __match_args__ = ('related',)  #20 (line in Coconut source)
        def __new__(cls, related: 'Relation[_coconut_typevar_A_0]'):  #20 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #20 (line in Coconut source)
        @_coconut.property  #20 (line in Coconut source)
        def related(self) -> 'Relation[_coconut_typevar_A_0]':  #20 (line in Coconut source)
            raise _coconut.NotImplementedError()  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    class _coconut_data_fields_TransitiveRelation(_coconut.NamedTuple("TransitiveRelation", [("related", 'Relation[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #20 (line in Coconut source)
        __slots__ = ()  #20 (line in Coconut source)
@ordered  #19 (line in Coconut source)
class TransitiveRelation(_coconut_data_fields_TransitiveRelation[_coconut_typevar_A_0], Algebraic, _coconut.typing.Generic[_coconut_typevar_A_0]):  #20 (line in Coconut source)
    """
    newtype TransitiveRelation a = TransitiveRelation {fromTransitive :: Relation a}
    """  #23 (line in Coconut source)

    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('related',)  #20 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        related: Relation[_coconut_typevar_A_0]  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (related,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #20 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #20 (line in Coconut source)
        __iter_getitem__ = None  #20 (line in Coconut source)

    @_coconut_tco  #25 (line in Coconut source)
    def __overlay__(self, other: T.Any) -> TransitiveRelation[_coconut_typevar_A_0]:  #25 (line in Coconut source)
        return _coconut_tail_call_of(TransitiveRelation)(  #25 (line in Coconut source)
            overlay(self.related, other.related))  #26 (line in Coconut source)


    @_coconut_tco  #29 (line in Coconut source)
    def __connect__(self, other: T.Any) -> TransitiveRelation[_coconut_typevar_A_0]:  #29 (line in Coconut source)
        return _coconut_tail_call_of(TransitiveRelation)(  #29 (line in Coconut source)
            connect(self.related, other.related))  #30 (line in Coconut source)


    @staticmethod  #33 (line in Coconut source)
    @_coconut_tco  #34 (line in Coconut source)
    def __vertex__(x: T.Any) -> TransitiveRelation[T.Any]:  #34 (line in Coconut source)
        return _coconut_tail_call_of(TransitiveRelation)(vertex(x))  #34 (line in Coconut source)


    @staticmethod  #36 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    def __mempty__() -> TransitiveRelation[T.Any]:  #37 (line in Coconut source)
        return _coconut_tail_call_of(TransitiveRelation)(empty)  #37 (line in Coconut source)


    @_coconut_tco  #39 (line in Coconut source)
    def __toAdjacencyMap__(self) -> T.Any:  #39 (line in Coconut source)
        return _coconut_tail_call_of(toRelation(self).__toAdjacencyMap__)()  #39 (line in Coconut source)


    def __eq__(  #41 (line in Coconut source)
        self,  #42 (line in Coconut source)
        other: object  #43 (line in Coconut source)
        ) -> bool:  #44 (line in Coconut source)
        return (isinstance)(other, TransitiveRelation) and toRelation(self) == toRelation(  #44 (line in Coconut source)
            other)  #45 (line in Coconut source)


    def __ne__(self, other: object) -> bool:  #48 (line in Coconut source)
        return not self == other  #48 (line in Coconut source)


    def __hash__(self) -> int:  #50 (line in Coconut source)
        return hash(toRelation(self))  #50 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __orderKey__(self) -> T.Any:  #52 (line in Coconut source)
        return _coconut_tail_call_of(toRelation(self).__orderKey__)()  #52 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __showsPrec__(self, d: int) -> (_coconut.typing.Callable[[str], str]):  #54 (line in Coconut source)
        return _coconut_tail_call_of(showsPrec)(d, toRelation(self))  #54 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('related',))  #54 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #57 (line in Coconut source)

@_coconut_tco  #58 (line in Coconut source)
def fromRelation(r: Relation[_coconut_typevar_A_1]) -> TransitiveRelation[_coconut_typevar_A_1]:  #57 (line in Coconut source)
    """fromRelation :: Relation a -> TransitiveRelation a"""  #58 (line in Coconut source)
    return _coconut_tail_call_of(TransitiveRelation)(r)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRelation)  #57 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #62 (line in Coconut source)

@_coconut_tco  #63 (line in Coconut source)
def toRelation(r: TransitiveRelation[_coconut_typevar_A_2]) -> Relation[_coconut_typevar_A_2]:  #62 (line in Coconut source)
    """toRelation :: Ord a => TransitiveRelation a -> Relation a"""  #63 (line in Coconut source)
    return _coconut_tail_call_of(transitiveClosure)(r.related)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRelation)  #62 (line in Coconut source)


__all__ = [  #67 (line in Coconut source)
    "TransitiveRelation",  #68 (line in Coconut source)
    "fromRelation",  #69 (line in Coconut source)
    "toRelation"]  #70 (line in Coconut source)
