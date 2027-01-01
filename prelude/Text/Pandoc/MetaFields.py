#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe23802bd

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Text/Pandoc/MetaFields.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Pandoc.MetaFields: the fields of a document's metadata, in the order that
they were added in. They're frozendicts, which keep that order already. Import
this qualified:
    import prelude.Text.Pandoc.MetaFields as MF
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.classes import liftA2  #10 (line in Coconut source)
from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)


#: type MetaFields a -- a mapping from Text to a
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #15 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    MetaFields = _coconut.TypeAliasType("MetaFields", 'T.Mapping[str, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    MetaFields = _coconut_type_alias('MetaFields', 'T.Mapping[str, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #15 (line in Coconut source)



#: empty :: MetaFields a
empty: T.Any = frozendict()  #19 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #19 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #22 (line in Coconut source)

@_coconut_tco  #23 (line in Coconut source)
def singleton(key: str, x: _coconut_typevar_A_1) -> MetaFields[_coconut_typevar_A_1]:  #22 (line in Coconut source)
    """singleton :: Text -> a -> MetaFields a"""  #23 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({key: x})  #24 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #22 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #27 (line in Coconut source)

@_coconut_tco  #28 (line in Coconut source)
def fromList(items: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, _coconut_typevar_A_2])]) -> MetaFields[_coconut_typevar_A_2]:  #27 (line in Coconut source)
    """fromList :: [(Text, a)] -> MetaFields a"""  #28 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(items)  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #27 (line in Coconut source)


def null(fields: MetaFields[T.Any]) -> bool:  #32 (line in Coconut source)
    """null :: MetaFields a -> Bool"""  #33 (line in Coconut source)
    return not fields  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #32 (line in Coconut source)


def size(fields: MetaFields[T.Any]) -> int:  #37 (line in Coconut source)
    """size :: MetaFields a -> Int"""  #38 (line in Coconut source)
    return len(fields)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #37 (line in Coconut source)


def member(key: str, fields: MetaFields[T.Any]) -> bool:  #42 (line in Coconut source)
    """member :: Text -> MetaFields a -> Bool"""  #43 (line in Coconut source)
    return key in fields  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(member)  #42 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #47 (line in Coconut source)

@_coconut_tco  #48 (line in Coconut source)
def lookup(key: str, fields: MetaFields[_coconut_typevar_A_3]) -> Maybe[_coconut_typevar_A_3]:  #47 (line in Coconut source)
    """lookup :: Text -> MetaFields a -> Maybe a"""  #48 (line in Coconut source)
    if key in fields:  #49 (line in Coconut source)
        return _coconut_tail_call_of(Just)(fields[key])  #49 (line in Coconut source)
    return nothing  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #47 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #52 (line in Coconut source)

@_coconut_tco  #53 (line in Coconut source)
def findWithDefault(default: _coconut_typevar_A_4, key: str, fields: MetaFields[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #52 (line in Coconut source)
    """findWithDefault :: a -> Text -> MetaFields a -> a"""  #53 (line in Coconut source)
    return _coconut_tail_call_of(fields.get)(key, default)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findWithDefault)  #52 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #57 (line in Coconut source)

@_coconut_tco  #61 (line in Coconut source)
def insert(key: str, x: _coconut_typevar_A_5, fields: MetaFields[_coconut_typevar_A_5]) -> MetaFields[_coconut_typevar_A_5]:  #57 (line in Coconut source)
    """
    insert :: Text -> a -> MetaFields a -> MetaFields a
    -- a field that's there already keeps its place
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({**fields, key: x})  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #57 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #65 (line in Coconut source)

@_coconut_tco  #74 (line in Coconut source)
def insertWith(  #65 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_6, _coconut_typevar_A_6], _coconut_typevar_A_6],  #66 (line in Coconut source)
    key: str,  #67 (line in Coconut source)
    x: _coconut_typevar_A_6,  #68 (line in Coconut source)
    fields: MetaFields[_coconut_typevar_A_6]  #69 (line in Coconut source)
    ) -> MetaFields[_coconut_typevar_A_6]:  #70 (line in Coconut source)
    """
    insertWith :: (a -> a -> a) -> Text -> a -> MetaFields a -> MetaFields a
    -- func gets the new value first, and then the old one
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(insert)(key, func(x, fields[key]) if key in fields else x, fields)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertWith)  #65 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #78 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def delete(key: str, fields: MetaFields[_coconut_typevar_A_7]) -> MetaFields[_coconut_typevar_A_7]:  #78 (line in Coconut source)
    """delete :: Text -> MetaFields a -> MetaFields a"""  #79 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({k: x for k, x in fields.items() if k != key})  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #78 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #83 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def adjust(func: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_A_8], key: str, fields: MetaFields[_coconut_typevar_A_8]) -> MetaFields[_coconut_typevar_A_8]:  #83 (line in Coconut source)
    """adjust :: (a -> a) -> Text -> MetaFields a -> MetaFields a"""  #84 (line in Coconut source)
    if key in fields:  #85 (line in Coconut source)
        return _coconut_tail_call_of(insert)(key, func(fields[key]), fields)  #85 (line in Coconut source)
    return fields  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjust)  #83 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #88 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def alter(  #88 (line in Coconut source)
    func: _coconut.typing.Callable[[Maybe[_coconut_typevar_A_9]], Maybe[_coconut_typevar_A_9]],  #89 (line in Coconut source)
    key: str,  #90 (line in Coconut source)
    fields: MetaFields[_coconut_typevar_A_9]  #91 (line in Coconut source)
    ) -> MetaFields[_coconut_typevar_A_9]:  #92 (line in Coconut source)
    """
    alter :: (Maybe a -> Maybe a) -> Text -> MetaFields a -> MetaFields a
    -- add, change, or delete a field
    """  #96 (line in Coconut source)
    _coconut_case_match_to_0 = func(lookup(key, fields))  #97 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #98 (line in Coconut source)
    if TYPE_CHECKING:  #98 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #98 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #98 (line in Coconut source)
        x = _coconut.unmatched  #98 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #98 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #98 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #98 (line in Coconut source)
            _coconut_case_match_check_0 = True  #98 (line in Coconut source)
    if _coconut_case_match_check_0:  #98 (line in Coconut source)
        x = _coconut_match_set_name_x  #98 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #98 (line in Coconut source)
        return _coconut_tail_call_of(insert)(key, x, fields)  #99 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #100 (line in Coconut source)
        if TYPE_CHECKING:  #100 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #100 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #100 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #100 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #100 (line in Coconut source)
                _coconut_case_match_check_0 = True  #100 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #100 (line in Coconut source)
            return _coconut_tail_call_of(delete)(key, fields)  #101 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #97 (line in Coconut source)
        if TYPE_CHECKING:  #97 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #97 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #97 (line in Coconut source)
                _coconut.match_already_handled()  #97 (line in Coconut source)
            else:  #97 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #97 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #97 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(alter)  #88 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #104 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def union(fields: MetaFields[_coconut_typevar_A_10], others: MetaFields[_coconut_typevar_A_10]) -> MetaFields[_coconut_typevar_A_10]:  #104 (line in Coconut source)
    """
    union :: MetaFields a -> MetaFields a -> MetaFields a
    -- the first's value, where a field is in both
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(unionWith)(lambda x, _: x, fields, others)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #104 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #112 (line in Coconut source)

@_coconut_tco  #117 (line in Coconut source)
def unionWith(  #112 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_11, _coconut_typevar_A_11], _coconut_typevar_A_11],  #113 (line in Coconut source)
    fields: MetaFields[_coconut_typevar_A_11],  #114 (line in Coconut source)
    others: MetaFields[_coconut_typevar_A_11]  #115 (line in Coconut source)
    ) -> MetaFields[_coconut_typevar_A_11]:  #116 (line in Coconut source)
    """unionWith :: (a -> a -> a) -> MetaFields a -> MetaFields a -> MetaFields a"""  #117 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({  #118 (line in Coconut source)
        **fields,  #119 (line in Coconut source)
        **{k: func(fields[k], x) if k in fields else x for k, x in others.items()}})  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWith)  #112 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #124 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #124 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def mapWithKey(func: _coconut.typing.Callable[[str, _coconut_typevar_A_12], _coconut_typevar_B_0], fields: MetaFields[_coconut_typevar_A_12]) -> MetaFields[_coconut_typevar_B_0]:  #124 (line in Coconut source)
    """mapWithKey :: (Text -> a -> b) -> MetaFields a -> MetaFields b"""  #125 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({k: func(k, x) for k, x in fields.items()})  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWithKey)  #124 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #129 (line in Coconut source)

def traverseWithKey(func: _coconut.typing.Callable[[str, _coconut_typevar_A_13], T.Any], fields: MetaFields[_coconut_typevar_A_13]) -> T.Any:  #129 (line in Coconut source)
    """
    traverseWithKey :: Applicative f =>
                       (Text -> a -> f b) -> MetaFields a -> f (MetaFields b)
    """  #133 (line in Coconut source)
    return reduce(  #134 (line in Coconut source)
        lambda acc, item: liftA2(  #135 (line in Coconut source)
            T.cast(T.Any, lambda done, x: insert(item[0], x, done)), acc, func(*item)),  #136 (line in Coconut source)
        fields.items(),  #138 (line in Coconut source)
        pure(empty))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseWithKey)  #129 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #143 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #143 (line in Coconut source)

def foldrWithKey(func: _coconut.typing.Callable[[str, _coconut_typevar_A_14, _coconut_typevar_B_1], _coconut_typevar_B_1], z: _coconut_typevar_B_1, fields: MetaFields[_coconut_typevar_A_14]) -> _coconut_typevar_B_1:  #143 (line in Coconut source)
    """foldrWithKey :: (Text -> a -> b -> b) -> b -> MetaFields a -> b"""  #144 (line in Coconut source)
    return reduce(lambda acc, item: func(*item, acc), reversed(tuple(fields.items())), z)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrWithKey)  #143 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #148 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_15], bool], fields: MetaFields[_coconut_typevar_A_15]) -> MetaFields[_coconut_typevar_A_15]:  #148 (line in Coconut source)
    """filter :: (a -> Bool) -> MetaFields a -> MetaFields a"""  #149 (line in Coconut source)
    return _coconut_tail_call_of(filterWithKey)(lambda _, x: pred(x), fields)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #148 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #154 (line in Coconut source)
def filterWithKey(pred: _coconut.typing.Callable[[str, _coconut_typevar_A_16], bool], fields: MetaFields[_coconut_typevar_A_16]) -> MetaFields[_coconut_typevar_A_16]:  #153 (line in Coconut source)
    """filterWithKey :: (Text -> a -> Bool) -> MetaFields a -> MetaFields a"""  #154 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({k: x for k, x in fields.items() if pred(k, x)})  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterWithKey)  #153 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #158 (line in Coconut source)

def toList(fields: MetaFields[_coconut_typevar_A_17]) -> T.List[(_coconut.typing.Tuple[str, _coconut_typevar_A_17])]:  #158 (line in Coconut source)
    """toList :: MetaFields a -> [(Text, a)]"""  #159 (line in Coconut source)
    return list(fields.items())  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #158 (line in Coconut source)


def keys(fields: MetaFields[T.Any]) -> T.List[str]:  #163 (line in Coconut source)
    """keys :: MetaFields a -> [Text]"""  #164 (line in Coconut source)
    return list(fields)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keys)  #163 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #168 (line in Coconut source)

def elems(fields: MetaFields[_coconut_typevar_A_18]) -> T.List[_coconut_typevar_A_18]:  #168 (line in Coconut source)
    """elems :: MetaFields a -> [a]"""  #169 (line in Coconut source)
    return list(fields.values())  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elems)  #168 (line in Coconut source)


__all__ = [  #173 (line in Coconut source)
    "MetaFields",  #174 (line in Coconut source)
    "empty",  #175 (line in Coconut source)
    "singleton",  #176 (line in Coconut source)
    "fromList",  #177 (line in Coconut source)
    "null",  #178 (line in Coconut source)
    "size",  #179 (line in Coconut source)
    "member",  #180 (line in Coconut source)
    "lookup",  #181 (line in Coconut source)
    "findWithDefault",  #182 (line in Coconut source)
    "insert",  #183 (line in Coconut source)
    "insertWith",  #184 (line in Coconut source)
    "delete",  #185 (line in Coconut source)
    "adjust",  #186 (line in Coconut source)
    "alter",  #187 (line in Coconut source)
    "union",  #188 (line in Coconut source)
    "unionWith",  #189 (line in Coconut source)
    "mapWithKey",  #190 (line in Coconut source)
    "traverseWithKey",  #191 (line in Coconut source)
    "foldrWithKey",  #192 (line in Coconut source)
    "filter",  #193 (line in Coconut source)
    "filterWithKey",  #194 (line in Coconut source)
    "toList",  #195 (line in Coconut source)
    "keys",  #196 (line in Coconut source)
    "elems"]  #197 (line in Coconut source)
