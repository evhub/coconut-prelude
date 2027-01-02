#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x433d5306

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/SBV/List.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.SBV.List: symbolic lists, whose length isn't known either. Everything here works for symbolic
strings too, whose elements are characters.

The prelude's own solver doesn't know about lists, so questions about them need Z3.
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.types import error  #10 (line in Coconut source)
from prelude.Data.SBV.Core.Data import also_evaluates  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Data import lifted  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Data import literalOf  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Data import make  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Data import SBool  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Data import SBV  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import symbolicKind  #19 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KBool  #19 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KChar  #19 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import Kind  #19 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KList  #19 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KString  #19 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KUnbounded  #19 (line in Coconut source)
from prelude.Data.SBV.Core.Model import ite  #28 (line in Coconut source)
from prelude.Data.SBV.Core.Model import sNot  #28 (line in Coconut source)

#: a list, or a string
if TYPE_CHECKING:  #31 (line in Coconut source)
    _Seq = _coconut.TypeAliasType("_Seq", 'SBV[T.Any]')  # type: _coconut.typing.TypeAlias  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    _Seq = _coconut_type_alias('_Seq', 'SBV[T.Any]', _coconut.globals())  #31 (line in Coconut source)



@_coconut_tco  #34 (line in Coconut source)
def _element(xs: _Seq) -> Kind:  #34 (line in Coconut source)
    """What a list's elements are."""  #35 (line in Coconut source)
    if xs.kind == KString():  #36 (line in Coconut source)
        return _coconut_tail_call_of(KChar)()  #36 (line in Coconut source)
    if (isinstance)(xs.kind, KList):  #36 (line in Coconut source)
        return xs.kind.element  #36 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #36 (line in Coconut source)
        f"Data.SBV.List: expected a list or a string, not an {symbolicKind(xs.kind)}")  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_element)  #34 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def _list_of(kind: Kind) -> Kind:  #41 (line in Coconut source)
    if kind == KChar():  #41 (line in Coconut source)
        return _coconut_tail_call_of(KString)()  #41 (line in Coconut source)
    return _coconut_tail_call_of(KList)(kind)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list_of)  #41 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def _whole(x: _coconut.typing.Union[SBV[int], int]) -> SBV[int]:  #44 (line in Coconut source)
    return _coconut_tail_call_of(lifted)(KUnbounded(), x)  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole)  #44 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def _empty(xs: _Seq) -> _Seq:  #47 (line in Coconut source)
    return _coconut_tail_call_of(literalOf)(xs.kind, "" if xs.kind == KString() else ())  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_empty)  #47 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def length(xs: _Seq) -> SBV[int]:  #50 (line in Coconut source)
    """
    length :: SymVal a => SList a -> SInteger
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(make)("length", None, (xs,), KUnbounded())  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #50 (line in Coconut source)


def null(xs: _Seq) -> SBool:  #57 (line in Coconut source)
    """
    null :: SymVal a => SList a -> SBool
    """  #60 (line in Coconut source)
    return length(xs) == 0  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #57 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def nil(kind: Kind) -> _Seq:  #64 (line in Coconut source)
    """
    nil :: SymVal a => SList a
    -- an empty list, from the kind of its elements
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(literalOf)(_list_of(kind), ())  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nil)  #64 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def singleton(x: SBV[T.Any]) -> _Seq:  #72 (line in Coconut source)
    """
    singleton :: SymVal a => SBV a -> SList a
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(make)("unit", None, (x,), _list_of(x.kind))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #72 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def append(xs: _Seq, ys: T.Any) -> _Seq:  #79 (line in Coconut source)
    """
    (++) :: SymVal a => SList a -> SList a -> SList a
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(make)("++", None, (xs, lifted(xs.kind, ys)), xs.kind)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #79 (line in Coconut source)


def concat(xss: _coconut.typing.Sequence[_Seq]) -> _Seq:  #86 (line in Coconut source)
    """
    concat :: SymVal a => [SList a] -> SList a
    -- a number of lists that's known, one after another
    """  #90 (line in Coconut source)
    return reduce(append, xss)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concat)  #86 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def implode(xs: _coconut.typing.Sequence[SBV[T.Any]]) -> _Seq:  #94 (line in Coconut source)
    """
    implode :: SymVal a => [SBV a] -> SList a
    -- a list from its elements, of which there's at least one
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of((concat))(  #99 (line in Coconut source)
        (list)(  #102 (line in Coconut source)
        (map)(singleton, xs)))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(implode)  #94 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def cons(x: SBV[T.Any], xs: _Seq) -> _Seq:  #107 (line in Coconut source)
    """
    (.:) :: SymVal a => SBV a -> SList a -> SList a
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(append)(singleton(x), xs)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #107 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def snoc(xs: _Seq, x: T.Any) -> _Seq:  #114 (line in Coconut source)
    """
    snoc :: SymVal a => SList a -> SBV a -> SList a
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(append)(xs, singleton(lifted(_element(xs), x)))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #114 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def head(xs: _Seq) -> SBV[T.Any]:  #121 (line in Coconut source)
    """
    head :: SymVal a => SList a -> SBV a
    -- the first element, which can be anything if there's none
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(elemAt)(xs, 0)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #121 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def tail(xs: _Seq) -> _Seq:  #129 (line in Coconut source)
    """
    tail :: SymVal a => SList a -> SList a
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(subList)(xs, 1, length(xs) - 1)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #129 (line in Coconut source)


def uncons(xs: _Seq) -> (_coconut.typing.Tuple[SBV[T.Any], _Seq]):  #136 (line in Coconut source)
    """
    uncons :: SymVal a => SList a -> (SBV a, SList a)
    """  #139 (line in Coconut source)
    return (head(xs), tail(xs))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #136 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def init(xs: _Seq) -> _Seq:  #143 (line in Coconut source)
    """
    init :: SymVal a => SList a -> SList a
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(subList)(xs, 0, length(xs) - 1)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(init)  #143 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def last(xs: _Seq) -> SBV[T.Any]:  #150 (line in Coconut source)
    """
    last :: SymVal a => SList a -> SBV a
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(elemAt)(xs, length(xs) - 1)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #150 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #165 (line in Coconut source)
def list_(  #157 (line in Coconut source)
    nilCase: SBV[_coconut_typevar_B_0],  #158 (line in Coconut source)
    consCase: _coconut.typing.Callable[[SBV[T.Any], _Seq], SBV[_coconut_typevar_B_0]],  #159 (line in Coconut source)
    xs: _Seq  #160 (line in Coconut source)
    ) -> SBV[_coconut_typevar_B_0]:  #161 (line in Coconut source)
    """
    list :: (SymVal a, SymVal b) => SBV b -> (SBV a -> SList a -> SBV b) -> SList a -> SBV b
    -- one thing for an empty list, and another for one with a first element and a rest
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(ite)(null(xs), nilCase, consCase(head(xs), tail(xs)))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(list_)  #157 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def listToListAt(xs: _Seq, i: _coconut.typing.Union[SBV[int], int]) -> _Seq:  #169 (line in Coconut source)
    """
    listToListAt :: SymVal a => SList a -> SInteger -> SList a
    -- a list of only the element at some place, or an empty one
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(subList)(xs, i, 1)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listToListAt)  #169 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def elemAt(xs: _Seq, i: _coconut.typing.Union[SBV[int], int]) -> SBV[T.Any]:  #177 (line in Coconut source)
    """
    elemAt :: SymVal a => SList a -> SInteger -> SBV a
    -- the element at some place, which can be anything if there is none
    """  #181 (line in Coconut source)
    place = _whole(i)  #182 (line in Coconut source)
    if xs.op == "literal" and place.op == "literal" and 0 <= place.info < len(xs.info):  #183 (line in Coconut source)
        return _coconut_tail_call_of(literalOf)(_element(xs), xs.info[place.info])  #184 (line in Coconut source)
    return _coconut_tail_call_of(make)("nth", None, (xs, place), _element(xs))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemAt)  #177 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def elem(x: T.Any, xs: _Seq) -> SBool:  #188 (line in Coconut source)
    """
    elem :: (Eq a, SymVal a) => SBV a -> SList a -> SBool
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(isInfixOf)(singleton(lifted(_element(xs), x)), xs)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #188 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def notElem(x: T.Any, xs: _Seq) -> SBool:  #195 (line in Coconut source)
    """
    notElem :: (Eq a, SymVal a) => SBV a -> SList a -> SBool
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(sNot)(elem(x, xs))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #195 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def isInfixOf(xs: T.Any, ys: _Seq) -> SBool:  #202 (line in Coconut source)
    """
    isInfixOf :: (Eq a, SymVal a) => SList a -> SList a -> SBool
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(make)("contains", None, (ys, lifted(ys.kind, xs)), KBool())  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isInfixOf)  #202 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def isPrefixOf(xs: T.Any, ys: _Seq) -> SBool:  #209 (line in Coconut source)
    """
    isPrefixOf :: (Eq a, SymVal a) => SList a -> SList a -> SBool
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(make)("prefixOf", None, (lifted(ys.kind, xs), ys), KBool())  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPrefixOf)  #209 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def isSuffixOf(xs: T.Any, ys: _Seq) -> SBool:  #216 (line in Coconut source)
    """
    isSuffixOf :: (Eq a, SymVal a) => SList a -> SList a -> SBool
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(make)("suffixOf", None, (lifted(ys.kind, xs), ys), KBool())  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSuffixOf)  #216 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def take(n: _coconut.typing.Union[SBV[int], int], xs: _Seq) -> _Seq:  #223 (line in Coconut source)
    """
    take :: SymVal a => SInteger -> SList a -> SList a
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(subList)(xs, 0, n)  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #223 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def drop(n: _coconut.typing.Union[SBV[int], int], xs: _Seq) -> _Seq:  #230 (line in Coconut source)
    """
    drop :: SymVal a => SInteger -> SList a -> SList a
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(ite)(_whole(n) <= 0, xs, subList(xs, n, length(xs) - n))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #230 (line in Coconut source)


def splitAt(n: _coconut.typing.Union[SBV[int], int], xs: _Seq) -> (_coconut.typing.Tuple[_Seq, _Seq]):  #237 (line in Coconut source)
    """
    splitAt :: SymVal a => SInteger -> SList a -> (SList a, SList a)
    """  #240 (line in Coconut source)
    return (take(n, xs), drop(n, xs))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #237 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def subList(xs: _Seq, start: _coconut.typing.Union[SBV[int], int], size: _coconut.typing.Union[SBV[int], int]) -> _Seq:  #244 (line in Coconut source)
    """
    subList :: SymVal a => SList a -> SInteger -> SInteger -> SList a
    -- a part of a list: from some place, and how long it is at most. It's empty if that place is
    --  outside of the list
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(make)("slice", None, (xs, _whole(start), _whole(size)), xs.kind)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subList)  #244 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def replace(xs: _Seq, old: T.Any, new: T.Any) -> _Seq:  #253 (line in Coconut source)
    """
    replace :: (Eq a, SymVal a) => SList a -> SList a -> SList a -> SList a
    -- a list where the first time that one appears in it is replaced with another
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(make)("replace", None, (xs, lifted(xs.kind, old), lifted(xs.kind, new)), xs.kind)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replace)  #253 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def indexOf(xs: _Seq, ys: T.Any) -> SBV[int]:  #261 (line in Coconut source)
    """
    indexOf :: (Eq a, SymVal a) => SList a -> SList a -> SInteger
    -- where a list appears in another one, or -1
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(offsetIndexOf)(xs, ys, 0)  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexOf)  #261 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def offsetIndexOf(xs: _Seq, ys: T.Any, start: _coconut.typing.Union[SBV[int], int]) -> SBV[int]:  #269 (line in Coconut source)
    """
    offsetIndexOf :: (Eq a, SymVal a) => SList a -> SList a -> SInteger -> SInteger
    -- where it does for the first time from some place on
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(make)("indexOf", None, (xs, lifted(xs.kind, ys), _whole(start)), KUnbounded())  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(offsetIndexOf)  #269 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def strToNat(s: SBV[str]) -> SBV[int]:  #277 (line in Coconut source)
    """
    strToNat :: SString -> SInteger
    -- the number that a string's digits are, or -1
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(make)("toNat", None, (s,), KUnbounded())  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strToNat)  #277 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def natToStr(n: SBV[int]) -> SBV[str]:  #285 (line in Coconut source)
    """
    natToStr :: SInteger -> SString
    -- a number's digits, or an empty string for a negative one
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(make)("fromNat", None, (n,), KString())  #290 (line in Coconut source)


# What these are for values that are known:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(natToStr)  #285 (line in Coconut source)


def _found_at(xs: T.Any, ys: T.Any, start: int) -> int:  #296 (line in Coconut source)
    return next(  #297 (line in Coconut source)
        (i for i in range(start, len(xs) - len(ys) + 1) if xs[i:i + len(ys)] == ys), -1  #298 (line in Coconut source)
        ) if 0 <= start <= len(xs) else -1  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found_at)  #296 (line in Coconut source)


def _replaced(xs: T.Any, old: T.Any, new: T.Any) -> T.Any:  #302 (line in Coconut source)
    _coconut_where_place_0 = _found_at(xs, old, 0)  #304 (line in Coconut source)


    return xs if _coconut_where_place_0 < 0 else xs[:_coconut_where_place_0] + new + xs[_coconut_where_place_0 + len(old):]  #303 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replaced)  #302 (line in Coconut source)


def _sliced(xs: T.Any, start: int, size: int) -> T.Any:  #307 (line in Coconut source)
    return xs[start:start + size] if 0 <= start and size > 0 else xs[:0]  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sliced)  #307 (line in Coconut source)


def _number_from(s: str) -> int:  #311 (line in Coconut source)
    return int(s) if s and all(("0" <= c <= "9" for c in s)) else -1  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number_from)  #311 (line in Coconut source)


def _on_values(func: _coconut.typing.Callable[..., T.Any]) -> _coconut.typing.Callable[..., T.Any]:  #314 (line in Coconut source)
    return lambda _info, _kind, *args: func(*map(((lambda _coconut_obj: _coconut_obj.info) if TYPE_CHECKING else _coconut.operator.attrgetter("info")), args))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_values)  #314 (line in Coconut source)


also_evaluates(  #318 (line in Coconut source)
    _coconut_frozendict({"length": _on_values(len),  #319 (line in Coconut source)
    "unit": lambda _info, _kind, x: x.info if x.kind == KChar() else (x.info,),  #320 (line in Coconut source)
    "++": _on_values((_coconut.operator.add)),  #321 (line in Coconut source)
    "slice": _on_values(_sliced),  #322 (line in Coconut source)
    "contains": _on_values(lambda xs, ys: _found_at(xs, ys, 0) >= 0),  #323 (line in Coconut source)
    "prefixOf": _on_values(lambda xs, ys: ys[:len(xs)] == xs),  #324 (line in Coconut source)
    "suffixOf": _on_values(  #325 (line in Coconut source)
        lambda xs, ys: len(xs) <= len(ys) and ys[len(ys) - len(xs):] == xs),  #326 (line in Coconut source)
    "indexOf": _on_values(_found_at),  #328 (line in Coconut source)
    "replace": _on_values(_replaced),  #329 (line in Coconut source)
    "toNat": _on_values(_number_from),  #330 (line in Coconut source)
    "fromNat": _on_values(lambda n: str(n) if n >= 0 else "")}))  #331 (line in Coconut source)


__all__ = [  #335 (line in Coconut source)
    "append",  #336 (line in Coconut source)
    "concat",  #337 (line in Coconut source)
    "cons",  #338 (line in Coconut source)
    "drop",  #339 (line in Coconut source)
    "elem",  #340 (line in Coconut source)
    "elemAt",  #341 (line in Coconut source)
    "head",  #342 (line in Coconut source)
    "implode",  #343 (line in Coconut source)
    "indexOf",  #344 (line in Coconut source)
    "init",  #345 (line in Coconut source)
    "isInfixOf",  #346 (line in Coconut source)
    "isPrefixOf",  #347 (line in Coconut source)
    "isSuffixOf",  #348 (line in Coconut source)
    "last",  #349 (line in Coconut source)
    "length",  #350 (line in Coconut source)
    "list_",  #351 (line in Coconut source)
    "listToListAt",  #352 (line in Coconut source)
    "natToStr",  #353 (line in Coconut source)
    "nil",  #354 (line in Coconut source)
    "notElem",  #355 (line in Coconut source)
    "null",  #356 (line in Coconut source)
    "offsetIndexOf",  #357 (line in Coconut source)
    "replace",  #358 (line in Coconut source)
    "singleton",  #359 (line in Coconut source)
    "snoc",  #360 (line in Coconut source)
    "splitAt",  #361 (line in Coconut source)
    "strToNat",  #362 (line in Coconut source)
    "subList",  #363 (line in Coconut source)
    "tail",  #364 (line in Coconut source)
    "take",  #365 (line in Coconut source)
    "uncons"]  #366 (line in Coconut source)
