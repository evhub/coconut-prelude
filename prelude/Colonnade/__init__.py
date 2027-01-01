#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2158ffad

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Colonnade/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Colonnade: tables whose columns are described by functions (the colonnade
package).

    from prelude.base.classes import mconcat
    from prelude.Colonnade import headed, \\ascii
    data Person(name: str, age: int)
    person = mconcat([headed("Name", .name), headed("Age", .age ..> str)])
    print(ascii(person, [Person("David", 63), Person("Ava", 34)]))
    # +-------+-----+
    # | Name  | Age |
    # +-------+-----+
    # | David | 63  |
    # | Ava   | 34  |
    # +-------+-----+

A Colonnade[A, C] has columns that are made from an A, and cells that hold a C,
such as a str or HTML. mconcat and <> put columns next to each other, and
Data.Profunctor's lmap makes a Colonnade of a part of something into one of the whole.
Haskell's types also say whether there are headers, which is up to the columns here. cap
puts a header over several columns, and Colonnade.Encode has what other kinds of output need.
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



if TYPE_CHECKING:  #24 (line in Coconut source)
    import typing as T  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    try:  #24 (line in Coconut source)
        T = _coconut.typing  #24 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #24 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #24 (line in Coconut source)

from prelude.base.foldable import toList  #26 (line in Coconut source)
from prelude.base.types import Just  #27 (line in Coconut source)
from prelude.base.types import Maybe  #27 (line in Coconut source)
from prelude.base.types import maybe  #27 (line in Coconut source)
from prelude.Colonnade.Encode import annotateFinely  # NOQA (private)  # NOQA (private)  #28 (line in Coconut source)
from prelude.Colonnade.Encode import AnnotatedCornice  # NOQA (private)  # NOQA (private)  #28 (line in Coconut source)
from prelude.Colonnade.Encode import AnnotatedCorniceBase  # NOQA (private)  # NOQA (private)  #28 (line in Coconut source)
from prelude.Colonnade.Encode import AnnotatedCorniceCap  # NOQA (private)  # NOQA (private)  #28 (line in Coconut source)
from prelude.Colonnade.Encode import Colonnade  # NOQA (private)  # NOQA (private)  #28 (line in Coconut source)
from prelude.Colonnade.Encode import Cornice  # NOQA (private)  # NOQA (private)  #28 (line in Coconut source)
from prelude.Colonnade.Encode import CorniceBase  # NOQA (private)  # NOQA (private)  #28 (line in Coconut source)
from prelude.Colonnade.Encode import CorniceCap  # NOQA (private)  # NOQA (private)  #28 (line in Coconut source)
from prelude.Colonnade.Encode import Headed  # NOQA (private)  # NOQA (private)  #28 (line in Coconut source)
from prelude.Colonnade.Encode import Header  # NOQA (private)  # NOQA (private)  #28 (line in Coconut source)
from prelude.Colonnade.Encode import Headless  # NOQA (private)  # NOQA (private)  #28 (line in Coconut source)
from prelude.Colonnade.Encode import OneColonnade  # NOQA (private)  # NOQA (private)  #28 (line in Coconut source)
from prelude.Colonnade.Encode import OneCornice  # NOQA (private)  # NOQA (private)  #28 (line in Coconut source)
from prelude.Colonnade.Encode import row  # NOQA (private)  # NOQA (private)  #28 (line in Coconut source)
from prelude.Colonnade.Encode import sizeColumns  # NOQA (private)  # NOQA (private)  #28 (line in Coconut source)
from prelude.Colonnade.Encode import uncapAnnotated  # NOQA (private)  # NOQA (private)  #28 (line in Coconut source)
from prelude.Colonnade.Encode import _levels  # NOQA (private)  # NOQA (private)  #28 (line in Coconut source)
from prelude.Colonnade.Encode import _size_of  # NOQA (private)  # NOQA (private)  #28 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #50 (line in Coconut source)

@_coconut_tco  #54 (line in Coconut source)
def singleton(head: Header[_coconut_typevar_C_0], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_C_0]) -> Colonnade[_coconut_typevar_A_0, _coconut_typevar_C_0]:  #50 (line in Coconut source)
    """
    singleton :: h c -> (a -> c) -> Colonnade h a c
    -- a column with a Headed or Headless header
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(Colonnade)((OneColonnade(head, func),))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #50 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #58 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #58 (line in Coconut source)

@_coconut_tco  #61 (line in Coconut source)
def headed(title: _coconut_typevar_C_1, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_C_1]) -> Colonnade[_coconut_typevar_A_1, _coconut_typevar_C_1]:  #58 (line in Coconut source)
    """
    headed :: c -> (a -> c) -> Colonnade Headed a c
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(singleton)(Headed(title), func)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headed)  #58 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #65 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #65 (line in Coconut source)

@_coconut_tco  #68 (line in Coconut source)
def headless(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_C_2]) -> Colonnade[_coconut_typevar_A_2, _coconut_typevar_C_2]:  #65 (line in Coconut source)
    """
    headless :: (a -> c) -> Colonnade Headless a c
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(singleton)(Headless(), func)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headless)  #65 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def _changed(  #72 (line in Coconut source)
    head: _coconut.typing.Callable[[Header[T.Any]], Header[T.Any]],  #73 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], (_coconut.typing.Callable[[T.Any], T.Any])],  #74 (line in Coconut source)
    colonnade: Colonnade[T.Any, T.Any]  #75 (line in Coconut source)
    ) -> Colonnade[T.Any, T.Any]:  #76 (line in Coconut source)
    return _coconut_tail_call_of(Colonnade)(tuple(  #77 (line in Coconut source)
        (OneColonnade(head(column.oneColonnadeHead), func(column.oneColonnadeEncode))  #78 (line in Coconut source)
        for column in colonnade.getColonnade)))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed)  #72 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #83 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #83 (line in Coconut source)

@_coconut_tco  #86 (line in Coconut source)
def mapHeaderContent(func: _coconut.typing.Callable[[_coconut_typevar_C_3], _coconut_typevar_C_3], colonnade: Colonnade[_coconut_typevar_A_3, _coconut_typevar_C_3]) -> Colonnade[_coconut_typevar_A_3, _coconut_typevar_C_3]:  #83 (line in Coconut source)
    """
    mapHeaderContent :: Functor h => (c -> c) -> Colonnade h a c -> Colonnade h a c
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(_changed)(_coconut.operator.methodcaller("__fmap__", func), ident, colonnade)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapHeaderContent)  #83 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #90 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #90 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def mapHeadedness(  #90 (line in Coconut source)
    func: _coconut.typing.Callable[[Header[_coconut_typevar_C_4]], Header[_coconut_typevar_C_4]],  #91 (line in Coconut source)
    colonnade: Colonnade[_coconut_typevar_A_4, _coconut_typevar_C_4]  #92 (line in Coconut source)
    ) -> Colonnade[_coconut_typevar_A_4, _coconut_typevar_C_4]:  #93 (line in Coconut source)
    """
    mapHeadedness :: (forall x. h x -> h' x) -> Colonnade h a c -> Colonnade h' a c
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(_changed)(func, ident, colonnade)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapHeadedness)  #90 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #100 (line in Coconut source)
_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def toHeadless(colonnade: Colonnade[_coconut_typevar_A_5, _coconut_typevar_C_5]) -> Colonnade[_coconut_typevar_A_5, _coconut_typevar_C_5]:  #100 (line in Coconut source)
    """
    toHeadless :: Colonnade h a c -> Colonnade Headless a c
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(mapHeadedness)(const(Headless()), colonnade)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toHeadless)  #100 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #107 (line in Coconut source)
_coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def fromMaybe(default: _coconut_typevar_C_6, colonnade: Colonnade[_coconut_typevar_A_6, _coconut_typevar_C_6]) -> Colonnade[Maybe[_coconut_typevar_A_6], _coconut_typevar_C_6]:  #107 (line in Coconut source)
    """
    fromMaybe :: c -> Colonnade f a c -> Colonnade f (Maybe a) c
    -- with the default in every cell of a row that's made from Nothing
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(_changed)(ident, (lambda func: _coconut_partial(maybe, default, func)), colonnade)  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromMaybe)  #107 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #115 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #115 (line in Coconut source)
_coconut_typevar_C_7 = _coconut.typing.TypeVar("_coconut_typevar_C_7", infer_variance=True)  #115 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def columns(  #115 (line in Coconut source)
    cell: _coconut.typing.Callable[[_coconut_typevar_B_0, _coconut_typevar_A_7], _coconut_typevar_C_7],  #116 (line in Coconut source)
    head: _coconut.typing.Callable[[_coconut_typevar_B_0], Header[_coconut_typevar_C_7]],  #117 (line in Coconut source)
    xs: _coconut.typing.Iterable[_coconut_typevar_B_0]  #118 (line in Coconut source)
    ) -> Colonnade[_coconut_typevar_A_7, _coconut_typevar_C_7]:  #119 (line in Coconut source)
    """
    columns :: Foldable g => (b -> a -> c) -> (b -> f c) -> g b -> Colonnade f a c
    -- a column for each of some things
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(Colonnade)(tuple((OneColonnade(head(x), _coconut_partial(cell, x)) for x in toList(xs))))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(columns)  #115 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #127 (line in Coconut source)
_coconut_typevar_C_8 = _coconut.typing.TypeVar("_coconut_typevar_C_8", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #136 (line in Coconut source)
def bool_(  #127 (line in Coconut source)
    head: Header[_coconut_typevar_C_8],  #128 (line in Coconut source)
    test: _coconut.typing.Callable[[_coconut_typevar_A_8], bool],  #129 (line in Coconut source)
    if_true: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_C_8],  #130 (line in Coconut source)
    if_false: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_C_8]  #131 (line in Coconut source)
    ) -> Colonnade[_coconut_typevar_A_8, _coconut_typevar_C_8]:  #132 (line in Coconut source)
    """
    bool :: f c -> (a -> Bool) -> (a -> c) -> (a -> c) -> Colonnade f a c
    -- a column of two kinds of cells
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(singleton)(head, lambda x: if_true(x) if test(x) else if_false(x))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bool_)  #127 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #140 (line in Coconut source)
_coconut_typevar_C_9 = _coconut.typing.TypeVar("_coconut_typevar_C_9", infer_variance=True)  #140 (line in Coconut source)

@_coconut_tco  #148 (line in Coconut source)
def modifyWhen(  #140 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_C_9], _coconut_typevar_C_9],  #141 (line in Coconut source)
    test: _coconut.typing.Callable[[_coconut_typevar_A_9], bool],  #142 (line in Coconut source)
    colonnade: Colonnade[_coconut_typevar_A_9, _coconut_typevar_C_9]  #143 (line in Coconut source)
    ) -> Colonnade[_coconut_typevar_A_9, _coconut_typevar_C_9]:  #144 (line in Coconut source)
    """
    modifyWhen :: (c -> c) -> (a -> Bool) -> Colonnade f a c -> Colonnade f a c
    -- with a change to every cell of the rows that pass a test
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(_changed)(  #149 (line in Coconut source)
        ident, (lambda encode: (lambda x: func(encode(x)) if test(x) else encode(x))), colonnade)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyWhen)  #140 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #154 (line in Coconut source)
_coconut_typevar_C_10 = _coconut.typing.TypeVar("_coconut_typevar_C_10", infer_variance=True)  #154 (line in Coconut source)

@_coconut_tco  #161 (line in Coconut source)
def replaceWhen(  #154 (line in Coconut source)
    new: _coconut_typevar_C_10,  #155 (line in Coconut source)
    test: _coconut.typing.Callable[[_coconut_typevar_A_10], bool],  #156 (line in Coconut source)
    colonnade: Colonnade[_coconut_typevar_A_10, _coconut_typevar_C_10]  #157 (line in Coconut source)
    ) -> Colonnade[_coconut_typevar_A_10, _coconut_typevar_C_10]:  #158 (line in Coconut source)
    """
    replaceWhen :: c -> (a -> Bool) -> Colonnade f a c -> Colonnade f a c
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(modifyWhen)(const(new), test, colonnade)  #162 (line in Coconut source)


# Headers over several columns:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceWhen)  #154 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #168 (line in Coconut source)
_coconut_typevar_C_11 = _coconut.typing.TypeVar("_coconut_typevar_C_11", infer_variance=True)  #168 (line in Coconut source)

@_coconut_tco  #172 (line in Coconut source)
def cap(title: _coconut_typevar_C_11, colonnade: Colonnade[_coconut_typevar_A_11, _coconut_typevar_C_11]) -> Cornice[_coconut_typevar_A_11, _coconut_typevar_C_11]:  #168 (line in Coconut source)
    """
    cap :: c -> Colonnade h a c -> Cornice h (Cap Base) a c
    -- with a header over all of the columns' own
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(recap)(title, CorniceBase(colonnade))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cap)  #168 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #176 (line in Coconut source)
_coconut_typevar_C_12 = _coconut.typing.TypeVar("_coconut_typevar_C_12", infer_variance=True)  #176 (line in Coconut source)

@_coconut_tco  #180 (line in Coconut source)
def recap(title: _coconut_typevar_C_12, cornice: Cornice[_coconut_typevar_A_12, _coconut_typevar_C_12]) -> Cornice[_coconut_typevar_A_12, _coconut_typevar_C_12]:  #176 (line in Coconut source)
    """
    recap :: c -> Cornice h p a c -> Cornice h (Cap p) a c
    -- with another header over the others
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(CorniceCap)((OneCornice(title, cornice),))  #181 (line in Coconut source)


# Tables as text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recap)  #176 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #187 (line in Coconut source)

@_coconut_tco  #190 (line in Coconut source)
def ascii(colonnade: Colonnade[_coconut_typevar_A_13, str], xs: _coconut.typing.Iterable[_coconut_typevar_A_13]) -> str:  #187 (line in Coconut source)
    """
    ascii :: Foldable f => Colonnade Headed a String -> f a -> String
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(asciiCapped)(CorniceBase(colonnade), xs)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ascii)  #187 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #194 (line in Coconut source)

def asciiCapped(cornice: Cornice[_coconut_typevar_A_14, str], xs: _coconut.typing.Iterable[_coconut_typevar_A_14]) -> str:  #194 (line in Coconut source)
    """
    asciiCapped :: Foldable f => Cornice Headed p a String -> f a -> String
    -- a column gets wider if a header over it doesn't fit (Haskell's cuts it off)
    """  #198 (line in Coconut source)
    rows = list(toList(xs))  #199 (line in Coconut source)
    sized = _widened(0, annotateFinely(lambda x, y: x + y + 3, ident, len, rows, cornice))  #200 (line in Coconut source)
    colonnade = uncapAnnotated(sized)  #201 (line in Coconut source)
    sizes = [_width(_size_of(column.oneColonnadeHead)) for column in colonnade.getColonnade]  # type: ignore  #202 (line in Coconut source)
    return "".join([line + "\n" for line in [*(  #203 (line in Coconut source)
            line  #205 (line in Coconut source)
            for level in _levels(sized)  #206 (line in Coconut source)
            for widths in (list(map(_coconut_base_compose(_coconut.operator.itemgetter((0)), (_width, 0, False)), level)),)  #207 (line in Coconut source)
            for line in (_divider(widths), _cells(widths, map(_coconut.operator.itemgetter((1)), level)))),  #208 (line in Coconut source)
        _divider(sizes),  #210 (line in Coconut source)
        *(_cells(sizes, row(ident, colonnade, x)) for x in rows),  #211 (line in Coconut source)
        _divider(sizes)]])  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asciiCapped)  #194 (line in Coconut source)


def _divider(sizes: _coconut.typing.Sequence[int]) -> str:  #216 (line in Coconut source)
    return "".join(["+" + "-" * (n + 2) for n in sizes]) + "+"  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_divider)  #216 (line in Coconut source)


def _cells(sizes: _coconut.typing.Sequence[int], cells: _coconut.typing.Iterable[str]) -> str:  #220 (line in Coconut source)
    return "".join([f"| {cell:<{n}} " for n, cell in zip(sizes, cells)]) + "|"  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cells)  #220 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def _width(size: Maybe[int]) -> int:  #224 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(0, ident, size)  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_width)  #224 (line in Coconut source)


if TYPE_CHECKING:  #227 (line in Coconut source)
    @_coconut_tco  #227 (line in Coconut source)
    def _widened(least: int, cornice: AnnotatedCornice[T.Any, str]) -> AnnotatedCornice[T.Any, str]:  #227 (line in Coconut source)
        """A Cornice whose columns are wide enough for a width, and for each header over them."""  #227 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, AnnotatedCorniceBase, 'AnnotatedCorniceBase', 2)  # type: _coconut_matched_fields  #233 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Colonnade, 'Colonnade', 1)  # type: _coconut_matched_fields  #233 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, AnnotatedCorniceCap, 'AnnotatedCorniceCap', 2)  # type: _coconut_matched_fields  #243 (line in Coconut source)
        _coconut_case_item_0 = cornice  #233 (line in Coconut source)
        if _coconut.bool():  #234 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, AnnotatedCorniceBase)  #234 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(AnnotatedCorniceBase)(_coconut_case_item_0))[1]  #234 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Colonnade)  #234 (line in Coconut source)
            size = _coconut.data_fields_tuple(_coconut.fields_of(AnnotatedCorniceBase)(_coconut_case_item_0))[0]  #234 (line in Coconut source)
            columns = _coconut.data_fields_tuple(_coconut.fields_of(Colonnade)(_coconut_case_item_1))[0]  #234 (line in Coconut source)
            if (columns and _width(size) < least):  #234 (line in Coconut source)
                return AnnotatedCorniceBase(Just(least), Colonnade((  #235 (line in Coconut source)
                    *columns[:-1],  #236 (line in Coconut source)
                    columns[-1]._replace(oneColonnadeHead=columns[-1].oneColonnadeHead._replace(  #237 (line in Coconut source)
                        sizedSize=Just(least - sum(  #238 (line in Coconut source)
                            (_width(_size_of(column.oneColonnadeHead)) + 3 for column in columns[:-1]))))))))  #239 (line in Coconut source)
        _coconut_case_item_2 = cornice  #243 (line in Coconut source)
        if _coconut.bool():  #243 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, AnnotatedCorniceCap)  #243 (line in Coconut source)
            parts = _coconut.data_fields_tuple(_coconut.fields_of(AnnotatedCorniceCap)(_coconut_case_item_2))[1]  #243 (line in Coconut source)
            if parts:  #243 (line in Coconut source)
                found = [_fitted(0, part) for part in parts]  #244 (line in Coconut source)
                before = sum(  #245 (line in Coconut source)
                    (_width(part.oneCorniceBody.annotatedSize) + 3 for part in found[:-1]))  #246 (line in Coconut source)
                last = _fitted(least - before, found[-1])  #248 (line in Coconut source)
                return AnnotatedCorniceCap(  #249 (line in Coconut source)
                    Just(before + _width(last.oneCorniceBody.annotatedSize)), (*found[:-1], last))  #250 (line in Coconut source)
        return cornice  #252 (line in Coconut source)


else:  #227 (line in Coconut source)
    @_coconut_tco  #227 (line in Coconut source)
    @_coconut_match_params('0 least, cornice', {"least": 'int', "cornice": 'AnnotatedCornice[T.Any, str]', "return": 'AnnotatedCornice[T.Any, str]'})  #227 (line in Coconut source)
    def _widened(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #227 (line in Coconut source)
        """A Cornice whose columns are wide enough for a width, and for each header over them."""  #227 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #227 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #227 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #227 (line in Coconut source)
        if not _coconut_match_check_0:  #233 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("least" not in _coconut_match_kwargs):  #233 (line in Coconut source)
                _coconut_match_set_name_least = _coconut_match_args[0]  #233 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #233 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, AnnotatedCorniceBase if TYPE_CHECKING or _coconut_type(AnnotatedCorniceBase) is _coconut_type else _coconut_checkable(AnnotatedCorniceBase)):  #233 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, AnnotatedCorniceBase, 'AnnotatedCorniceBase', 2)  # type: _coconut_matched_fields  #233 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #233 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_1[0]  #233 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[1]  #233 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, Colonnade if TYPE_CHECKING or _coconut_type(Colonnade) is _coconut_type else _coconut_checkable(Colonnade)):  #233 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Colonnade, 'Colonnade', 1)  # type: _coconut_matched_fields  #233 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #233 (line in Coconut source)
                                _coconut_match_set_name_columns = _coconut_match_temp_3[0]  #233 (line in Coconut source)
                                if not _coconut_match_kwargs:  #233 (line in Coconut source)
                                    _coconut_match_check_0 = True  #233 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #233 (line in Coconut source)
                                _coconut_match_check_0 = None  #233 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_2, Colonnade, 'Colonnade', 1, ())  #233 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #233 (line in Coconut source)
                        _coconut_match_check_0 = None  #233 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, AnnotatedCorniceBase, 'AnnotatedCorniceBase', 2, ())  #233 (line in Coconut source)
            if _coconut_match_check_0:  #233 (line in Coconut source)
                least = _coconut_match_set_name_least  #233 (line in Coconut source)
                size = _coconut_match_set_name_size  #233 (line in Coconut source)
                columns = _coconut_match_set_name_columns  #233 (line in Coconut source)
                if (columns and _width(size) < least):  #234 (line in Coconut source)

                    return _coconut_tail_call_of(AnnotatedCorniceBase)(Just(least), Colonnade((  #235 (line in Coconut source)
                        *columns[:-1],  #236 (line in Coconut source)
                        columns[-1]._replace(oneColonnadeHead=columns[-1].oneColonnadeHead._replace(  #237 (line in Coconut source)
                            sizedSize=Just(least - sum(  #238 (line in Coconut source)
                                (_width(_size_of(column.oneColonnadeHead)) + 3 for column in columns[:-1]))))))))  #239 (line in Coconut source)
                else:  #234 (line in Coconut source)
                    _coconut_match_check_0 = False  #233 (line in Coconut source)

        if not _coconut_match_check_0:  #243 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("least" not in _coconut_match_kwargs):  #243 (line in Coconut source)
                _coconut_match_set_name_least = _coconut_match_args[0]  #243 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #243 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, AnnotatedCorniceCap if TYPE_CHECKING or _coconut_type(AnnotatedCorniceCap) is _coconut_type else _coconut_checkable(AnnotatedCorniceCap)):  #243 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, AnnotatedCorniceCap, 'AnnotatedCorniceCap', 2)  # type: _coconut_matched_fields  #243 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #243 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_5[1]  #243 (line in Coconut source)
                        if not _coconut_match_kwargs:  #243 (line in Coconut source)
                            _coconut_match_check_0 = True  #243 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #243 (line in Coconut source)
                        _coconut_match_check_0 = None  #243 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, AnnotatedCorniceCap, 'AnnotatedCorniceCap', 2, ())  #243 (line in Coconut source)
            if _coconut_match_check_0:  #243 (line in Coconut source)
                least = _coconut_match_set_name_least  #243 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #243 (line in Coconut source)
                if parts:  #243 (line in Coconut source)

                    found = [_fitted(0, part) for part in parts]  #244 (line in Coconut source)
                    before = sum(  #245 (line in Coconut source)
                        (_width(part.oneCorniceBody.annotatedSize) + 3 for part in found[:-1]))  #246 (line in Coconut source)
                    last = _fitted(least - before, found[-1])  #248 (line in Coconut source)
                    return _coconut_tail_call_of(AnnotatedCorniceCap)(  #249 (line in Coconut source)
                        Just(before + _width(last.oneCorniceBody.annotatedSize)), (*found[:-1], last))  #250 (line in Coconut source)
                else:  #243 (line in Coconut source)
                    _coconut_match_check_0 = False  #243 (line in Coconut source)

        if not _coconut_match_check_0:  #252 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("cornice" in _coconut_match_kwargs)):  #252 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("cornice")  #252 (line in Coconut source)
                _coconut_match_set_name_cornice = _coconut_match_temp_6  #252 (line in Coconut source)
                if not _coconut_match_kwargs:  #252 (line in Coconut source)
                    _coconut_match_check_0 = True  #252 (line in Coconut source)
            if _coconut_match_check_0:  #252 (line in Coconut source)
                cornice = _coconut_match_set_name_cornice  #252 (line in Coconut source)

                return cornice  #252 (line in Coconut source)



        if not _coconut_match_check_0:  #227 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _widened', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #227 (line in Coconut source)




@_coconut_tco  #255 (line in Coconut source)
def _fitted(least: int, part: OneCornice[str]) -> OneCornice[str]:  #255 (line in Coconut source)
    return _coconut_tail_call_of(part._replace)(  #256 (line in Coconut source)
        oneCorniceBody=_widened(  #257 (line in Coconut source)
            max(least, len(part.oneCorniceHead)), part.oneCorniceBody))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fitted)  #255 (line in Coconut source)


__all__ = [  #263 (line in Coconut source)
    "Colonnade",  #264 (line in Coconut source)
    "Cornice",  #265 (line in Coconut source)
    "Headed",  #266 (line in Coconut source)
    "Headless",  #267 (line in Coconut source)
    "headed",  #268 (line in Coconut source)
    "headless",  #269 (line in Coconut source)
    "singleton",  #270 (line in Coconut source)
    "fromMaybe",  #271 (line in Coconut source)
    "columns",  #272 (line in Coconut source)
    "bool_",  #273 (line in Coconut source)
    "replaceWhen",  #274 (line in Coconut source)
    "modifyWhen",  #275 (line in Coconut source)
    "mapHeaderContent",  #276 (line in Coconut source)
    "mapHeadedness",  #277 (line in Coconut source)
    "toHeadless",  #278 (line in Coconut source)
    "cap",  #279 (line in Coconut source)
    "recap",  #280 (line in Coconut source)
    "ascii",  #281 (line in Coconut source)
    "asciiCapped"]  #282 (line in Coconut source)
