#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7b02e1dd

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../../prelude-source/System/Console/CmdArgs/Implicit/Reader.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.CmdArgs.Implicit.Reader (from the cmdargs package): how to read
the values of each type.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
from collections import abc as _abc  #7 (line in Coconut source)
from fractions import Fraction as _Fraction  #8 (line in Coconut source)

from prelude.base.deriving import constructors_of  #10 (line in Coconut source)
from prelude.base.show import show  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Data.Int import FixedInt  #21 (line in Coconut source)
from prelude.Data.Word import Word  #22 (line in Coconut source)
from prelude.Data.Word import Word8  #22 (line in Coconut source)
from prelude.Data.Word import Word16  #22 (line in Coconut source)
from prelude.Data.Word import Word32  #22 (line in Coconut source)
from prelude.Data.Word import Word64  #22 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import parseBool  #23 (line in Coconut source)
from prelude.Text.Read import readMaybe  #24 (line in Coconut source)
from prelude.util import field_types  #25 (line in Coconut source)
from prelude.util import type_parts  #25 (line in Coconut source)


class Reader(_coconut.NamedTuple("Reader", [("readerHelp", 'str'), ("readerRead", '_coconut.typing.Callable[[T.Any, str], Either[str, T.Any]]'), ("readerBool", 'bool'), ("readerParts", 'int')])):  #28 (line in Coconut source)
    """
    data Reader = Reader {
        readerHelp :: String -- what the type is called in the help message
      , readerRead :: Any -> String -> Either String Any
        -- given the value so far, which a list is added to
      , readerBool :: Bool -- if it's turned on by its flag alone
      , readerParts :: Int -- how many values there are, with commas between them
      }
    """  #42 (line in Coconut source)


    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('readerHelp', 'readerRead', 'readerBool', 'readerParts')  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        readerHelp: str  #28 (line in Coconut source)
        readerRead: _coconut.typing.Callable[[T.Any, str], Either[str, T.Any]]  #28 (line in Coconut source)
        readerBool: bool  #28 (line in Coconut source)
        readerParts: int  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (readerHelp, readerRead, readerBool, readerParts,) = _coconut.data_field_getters(4)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    def __new__(cls,  #28 (line in Coconut source)
        readerHelp: str,  #29 (line in Coconut source)
        readerRead: _coconut.typing.Callable[[T.Any, str], Either[str, T.Any]],  #30 (line in Coconut source)
        readerBool: bool=False,  #31 (line in Coconut source)
        readerParts: int=1):  #32 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (readerHelp, readerRead, readerBool, readerParts))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1]}  #28 (line in Coconut source)
        _field_defaults = {"readerBool": __new__.__defaults__[0], "readerParts": __new__.__defaults__[1]}  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('readerHelp', 'readerRead', 'readerBool', 'readerParts'))  #28 (line in Coconut source)

@_coconut_tco  #45 (line in Coconut source)
def reader(tp: T.Any) -> Maybe[Reader]:  #45 (line in Coconut source)
    """
    reader :: Any -> Maybe Reader
    -- how to read a field of a type, which can be a list
    """  #49 (line in Coconut source)
    origin, args = type_parts(tp)  #50 (line in Coconut source)
    if _is_list(origin, args):  #51 (line in Coconut source)
        return _coconut_tail_call_of(_atom(args[0] if args else str).__fmap__)(_appending)  #52 (line in Coconut source)
    _coconut_case_match_to_0 = _constructors(origin)  #53 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #54 (line in Coconut source)
    if TYPE_CHECKING:  #54 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #54 (line in Coconut source)
        _coconut_match_set_name_constructor = _coconut.unmatched  #54 (line in Coconut source)
        constructor = _coconut.unmatched  #54 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #54 (line in Coconut source)
        _coconut_match_set_name_constructor = _coconut_case_match_to_0[0]  #54 (line in Coconut source)
        _coconut_case_match_check_0 = True  #54 (line in Coconut source)
    if _coconut_case_match_check_0:  #54 (line in Coconut source)
        constructor = _coconut_match_set_name_constructor  #54 (line in Coconut source)
    if _coconut_case_match_check_0 and not (len(constructor._fields) == 1):  #54 (line in Coconut source)
        _coconut_case_match_check_0 = False  #54 (line in Coconut source)

    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #54 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [constructor]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #54 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #54 (line in Coconut source)
        if TYPE_CHECKING:  #54 (line in Coconut source)
            assert len(constructor._fields) == 1  #54 (line in Coconut source)
        (field,) = field_types(constructor, args).values()  #55 (line in Coconut source)
        return _coconut_tail_call_of(reader(field).__fmap__)(_coconut_partial(_wrapped, constructor))  #56 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #57 (line in Coconut source)
        return _coconut_tail_call_of(_atom)(tp)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reader)  #45 (line in Coconut source)


def _is_list(origin: T.Any, args: T.Tuple[T.Any, ...]) -> bool:  #61 (line in Coconut source)
    return (origin in (list, _abc.Sequence, _abc.Iterable)  #62 (line in Coconut source)
        or origin is tuple  #63 (line in Coconut source)
        and args[1:] == (...,))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_list)  #61 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def _appending(inner: Reader) -> Reader:  #68 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def _coconut_where_added_0(old: T.Any, s: str) -> Either[str, T.Any]:  #70 (line in Coconut source)
        return _coconut_tail_call_of(inner.readerRead(old, s).__fmap__)(  #71 (line in Coconut source)
            lambda x: (*old, x) if (_coconut.isinstance)(old, tuple) else [*old, x])  #72 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_added_0, None, lambda: {"T": lambda: T, "str": lambda: str, "Either": lambda: Either})  #70 (line in Coconut source)


    return _coconut_tail_call_of(inner._replace)(readerRead=_coconut_where_added_0)  #69 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_appending)  #68 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def _wrapped(constructor: T.Any, inner: Reader) -> Reader:  #76 (line in Coconut source)
    return _coconut_tail_call_of(inner._replace)(readerRead=lambda old, s: (  #77 (line in Coconut source)
        inner.readerRead(tuple(old._asdict().values())[0], s).__fmap__(constructor)))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapped)  #76 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def _constructors(origin: T.Any) -> T.Tuple[T.Any, ...]:  #82 (line in Coconut source)
    """The constructors of a data type or union (none for other types)."""  #83 (line in Coconut source)
    if (_coconut.isinstance)(origin, type) and origin not in (Maybe, _Fraction):  #86 (line in Coconut source)
        return _coconut_tail_call_of(constructors_of)(origin)  #85 (line in Coconut source)
    return ()  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructors)  #82 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def _reading(kind: str, tp: T.Any) -> Maybe[Reader]:  #91 (line in Coconut source)
    return _coconut_tail_call_of(Just)(Reader(kind, lambda _, s: maybe(  #92 (line in Coconut source)
        Left(f"Could not read as type {tp.__name__}, {show(s)}"),  #93 (line in Coconut source)
        Right,  #94 (line in Coconut source)
        readMaybe(s, tp))))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reading)  #91 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def _atom(tp: T.Any) -> Maybe[Reader]:  #99 (line in Coconut source)
    """How to read a type that isn't a list."""  #100 (line in Coconut source)
    return _coconut_tail_call_of(_atom_of)(*type_parts(tp))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_atom)  #99 (line in Coconut source)


_WORDS = (Word, Word8, Word16, Word32, Word64)  #104 (line in Coconut source)


if TYPE_CHECKING:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    def _atom_of(origin: T.Any, args: T.Tuple[T.Any, ...]) -> Maybe[Reader]:  #107 (line in Coconut source)

        _coconut_case_item_0 = origin  #109 (line in Coconut source)
        if _coconut.bool():  #109 (line in Coconut source)
            return Just(Reader("ITEM", lambda _, s: Right(s)))  #109 (line in Coconut source)
        if _coconut.bool():  #110 (line in Coconut source)
            return _atom_of(str, ())  #110 (line in Coconut source)
        _coconut_case_item_1 = origin  #111 (line in Coconut source)
        if _coconut.bool():  #111 (line in Coconut source)
            return Just(Reader(  #111 (line in Coconut source)
                "BOOL",  #112 (line in Coconut source)
                lambda _, s: maybe(  #113 (line in Coconut source)
                    Left(f"Could not read as boolean, {show(s)}"), Right, parseBool(s)),  #114 (line in Coconut source)
                True))  #116 (line in Coconut source)
        _coconut_case_origin_0 = origin  #118 (line in Coconut source)
        if _coconut_case_origin_0 in _WORDS:  #118 (line in Coconut source)
            return _reading("NAT", _coconut_case_origin_0)  #118 (line in Coconut source)
        _coconut_case_origin_1 = origin  #119 (line in Coconut source)
        if _coconut_case_origin_1 is int or (_coconut.isinstance)(_coconut_case_origin_1, type) and (issubclass)(_coconut_case_origin_1, FixedInt):  #122 (line in Coconut source)
            return _reading("INT", _coconut_case_origin_1)  #124 (line in Coconut source)
        _coconut_case_item_2 = origin  #125 (line in Coconut source)
        if _coconut.bool():  #125 (line in Coconut source)
            return _reading("NUM", float)  #125 (line in Coconut source)
        # (a Ratio is its numerator and denominator)
        _coconut_case_item_3 = origin  #127 (line in Coconut source)
        if _coconut.bool():  #127 (line in Coconut source)
            return _several(_Fraction, (int, int))  #127 (line in Coconut source)
        _coconut_case_item_4 = origin  #128 (line in Coconut source)
        if _coconut.bool():  #128 (line in Coconut source)
            return _atom(args[0] if args else str).__fmap__(_coconut_partial(_changing, Just))  #128 (line in Coconut source)
        _coconut_case_item_5 = origin  #129 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #129 (line in Coconut source)
        _coconut_case_item_6 = args  #129 (line in Coconut source)
        if _coconut.bool():  #129 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence)  #129 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 2  #129 (line in Coconut source)
            first = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #129 (line in Coconut source)
            second = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #129 (line in Coconut source)
            if second is type(None):  #129 (line in Coconut source)
                return _atom(first)  #129 (line in Coconut source)
        _coconut_case_args_0 = _coconut_sentinel  #130 (line in Coconut source)
        _coconut_case_origin_2 = origin  #130 (line in Coconut source)
        if _is_list(_coconut_case_origin_2, _coconut_case_args_0):  #130 (line in Coconut source)
            return _atom(_coconut_case_args_0[0] if _coconut_case_args_0 else str).__fmap__(  #131 (line in Coconut source)
                _coconut_lambda_partial(_changing, lambda x: (x,) if _coconut_case_origin_2 is tuple else [x,]))  #132 (line in Coconut source)
        _coconut_case_item_7 = origin  #134 (line in Coconut source)
        if _coconut.bool():  #134 (line in Coconut source)
            _coconut_case_args_1 = _coconut_sentinel  #134 (line in Coconut source)
            return _several(lambda *xs: xs, _coconut_case_args_1)  #134 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_case_args_2 = _coconut_sentinel  #135 (line in Coconut source)
        _coconut_case_match_to_1 = _constructors(_coconut_case_origin_3)  #136 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #136 (line in Coconut source)
        if not TYPE_CHECKING:  #136 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)) else -1  #136 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #136 (line in Coconut source)
            if TYPE_CHECKING:  #136 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #136 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #136 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 0):  #136 (line in Coconut source)
                _coconut_case_match_check_1 = True  #136 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #136 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ()\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #136 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #136 (line in Coconut source)
            return nothing  #136 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #137 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #137 (line in Coconut source)
                if TYPE_CHECKING:  #137 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #137 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #137 (line in Coconut source)
                    _coconut_match_set_name_constructor = _coconut.unmatched  #137 (line in Coconut source)
                    constructor = _coconut.unmatched  #137 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 1):  #137 (line in Coconut source)
                    _coconut_match_set_name_constructor = _coconut_case_match_to_1[0]  #137 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #137 (line in Coconut source)
                if _coconut_case_match_check_1:  #137 (line in Coconut source)
                    constructor = _coconut_match_set_name_constructor  #137 (line in Coconut source)
                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #137 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (constructor,)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #137 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #137 (line in Coconut source)
                return _several(constructor, tuple(field_types(constructor, _coconut_case_args_2).values()))  #138 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #139 (line in Coconut source)
            if TYPE_CHECKING:  #139 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #139 (line in Coconut source)
                _coconut_match_set_name_several = _coconut.unmatched  #139 (line in Coconut source)
                several = _coconut.unmatched  #139 (line in Coconut source)
            _coconut_match_set_name_several = _coconut_case_match_to_1  #139 (line in Coconut source)
            _coconut_case_match_check_1 = True  #139 (line in Coconut source)
            if _coconut_case_match_check_1:  #139 (line in Coconut source)
                several = _coconut_match_set_name_several  #139 (line in Coconut source)
            if _coconut_case_match_check_1 and not (all((constructor._fields == () for constructor in several))):  #139 (line in Coconut source)
                _coconut_case_match_check_1 = False  #139 (line in Coconut source)

            if _coconut_case_match_check_1 is True:  #139 (line in Coconut source)
                if TYPE_CHECKING:  #139 (line in Coconut source)
                    assert all((constructor._fields == () for constructor in several))  #139 (line in Coconut source)
                return Just(_choice(_coconut_case_origin_3, several))  #140 (line in Coconut source)
        return nothing  #141 (line in Coconut source)


else:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    @_coconut_match_params('0 origin, args', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": 'Maybe[Reader]'})  #107 (line in Coconut source)
    def _atom_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #107 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #107 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #107 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #107 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #107 (line in Coconut source)
        if not _coconut_match_check_0:  #109 (line in Coconut source)
            if _coconut_match_args_len == 2:  #109 (line in Coconut source)
                if _coconut_match_args[0] == str:  #109 (line in Coconut source)
                    if not _coconut_match_kwargs:  #109 (line in Coconut source)
                        _coconut_match_check_0 = True  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)

                return _coconut_tail_call_of(Just)(Reader("ITEM", lambda _, s: Right(s)))  #109 (line in Coconut source)

        if not _coconut_match_check_0:  #110 (line in Coconut source)
            if _coconut_match_args_len == 2:  #110 (line in Coconut source)
                if _coconut_match_args[0] == T.Any:  #110 (line in Coconut source)
                    if not _coconut_match_kwargs:  #110 (line in Coconut source)
                        _coconut_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)

                return _coconut_tail_call_of(_atom_of)(str, ())  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            if _coconut_match_args_len == 2:  #111 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #111 (line in Coconut source)
                    if not _coconut_match_kwargs:  #111 (line in Coconut source)
                        _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)

                return _coconut_tail_call_of(Just)(Reader(  #111 (line in Coconut source)
                    "BOOL",  #112 (line in Coconut source)
                    lambda _, s: maybe(  #113 (line in Coconut source)
                        Left(f"Could not read as boolean, {show(s)}"), Right, parseBool(s)),  #114 (line in Coconut source)
                    True))  #116 (line in Coconut source)

        if not _coconut_match_check_0:  #118 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #118 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #118 (line in Coconut source)
                if not _coconut_match_kwargs:  #118 (line in Coconut source)
                    _coconut_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_match_check_0:  #118 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #118 (line in Coconut source)
                if origin in _WORDS:  #118 (line in Coconut source)

                    return _coconut_tail_call_of(_reading)("NAT", origin)  #118 (line in Coconut source)
                else:  #118 (line in Coconut source)
                    _coconut_match_check_0 = False  #118 (line in Coconut source)

        if not _coconut_match_check_0:  #119 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #119 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #119 (line in Coconut source)
                if not _coconut_match_kwargs:  #119 (line in Coconut source)
                    _coconut_match_check_0 = True  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #119 (line in Coconut source)
                if origin is int or (_coconut.isinstance)(origin, type) and (issubclass)(origin, FixedInt):  #122 (line in Coconut source)

                    return _coconut_tail_call_of(_reading)("INT", origin)  #124 (line in Coconut source)
                else:  #122 (line in Coconut source)
                    _coconut_match_check_0 = False  #119 (line in Coconut source)

        if not _coconut_match_check_0:  #125 (line in Coconut source)
            if _coconut_match_args_len == 2:  #125 (line in Coconut source)
                if _coconut_match_args[0] == float:  #125 (line in Coconut source)
                    if not _coconut_match_kwargs:  #125 (line in Coconut source)
                        _coconut_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)

                return _coconut_tail_call_of(_reading)("NUM", float)  #125 (line in Coconut source)


        if not _coconut_match_check_0:  #127 (line in Coconut source)
            if _coconut_match_args_len == 2:  #127 (line in Coconut source)
                if _coconut_match_args[0] == _Fraction:  #127 (line in Coconut source)
                    if not _coconut_match_kwargs:  #127 (line in Coconut source)
                        _coconut_match_check_0 = True  #127 (line in Coconut source)
            if _coconut_match_check_0:  #127 (line in Coconut source)

                return _coconut_tail_call_of(_several)(_Fraction, (int, int))  #127 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                if _coconut_match_args[0] == Maybe:  #128 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #128 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_0  #128 (line in Coconut source)
                    if not _coconut_match_kwargs:  #128 (line in Coconut source)
                        _coconut_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)
                args = _coconut_match_set_name_args  #128 (line in Coconut source)

                return _coconut_tail_call_of(_atom(args[0] if args else str).__fmap__)(_coconut_partial(_changing, Just))  #128 (line in Coconut source)

        if not _coconut_match_check_0:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 2:  #129 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #129 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #129 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #129 (line in Coconut source)
                        _coconut_match_set_name_first = _coconut_match_temp_1[0]  #129 (line in Coconut source)
                        _coconut_match_set_name_second = _coconut_match_temp_1[1]  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_0 = True  #129 (line in Coconut source)
            if _coconut_match_check_0:  #129 (line in Coconut source)
                first = _coconut_match_set_name_first  #129 (line in Coconut source)
                second = _coconut_match_set_name_second  #129 (line in Coconut source)
                if second is type(None):  #129 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #129 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==T.Union, (first, second) if second is type(None))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #129 (line in Coconut source)

                    return _coconut_tail_call_of(_atom)(first)  #129 (line in Coconut source)
                else:  #129 (line in Coconut source)
                    _coconut_match_check_0 = False  #129 (line in Coconut source)

        if not _coconut_match_check_0:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #130 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #130 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_2  #130 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_3  #130 (line in Coconut source)
                if not _coconut_match_kwargs:  #130 (line in Coconut source)
                    _coconut_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_match_check_0:  #130 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #130 (line in Coconut source)
                args = _coconut_match_set_name_args  #130 (line in Coconut source)
                if _is_list(origin, args):  #130 (line in Coconut source)

                    return _coconut_tail_call_of(_atom(args[0] if args else str).__fmap__)(_coconut_lambda_partial(  #131 (line in Coconut source)
                        _changing, lambda x: (x,) if origin is tuple else [x,]))  #132 (line in Coconut source)
                else:  #130 (line in Coconut source)
                    _coconut_match_check_0 = False  #130 (line in Coconut source)

        if not _coconut_match_check_0:  #134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #134 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #134 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #134 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_4  #134 (line in Coconut source)
                    if not _coconut_match_kwargs:  #134 (line in Coconut source)
                        _coconut_match_check_0 = True  #134 (line in Coconut source)
            if _coconut_match_check_0:  #134 (line in Coconut source)
                args = _coconut_match_set_name_args  #134 (line in Coconut source)

                return _coconut_tail_call_of(_several)(lambda *xs: xs, args)  #134 (line in Coconut source)

        if not _coconut_match_check_0:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #135 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #135 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #135 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_5  #135 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_6  #135 (line in Coconut source)
                if not _coconut_match_kwargs:  #135 (line in Coconut source)
                    _coconut_match_check_0 = True  #135 (line in Coconut source)
            if _coconut_match_check_0:  #135 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #135 (line in Coconut source)
                args = _coconut_match_set_name_args  #135 (line in Coconut source)

                _coconut_case_match_to_1 = _constructors(origin)  #136 (line in Coconut source)
                _coconut_case_match_check_1 = False  # type: _coconut.bool  #136 (line in Coconut source)
                if not TYPE_CHECKING:  #136 (line in Coconut source)
                    _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)) else -1  #136 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #136 (line in Coconut source)
                    if TYPE_CHECKING:  #136 (line in Coconut source)
                        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #136 (line in Coconut source)
                        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #136 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 0):  #136 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #136 (line in Coconut source)
                    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #136 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ()\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #136 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #136 (line in Coconut source)
                    return nothing  #136 (line in Coconut source)
                if _coconut_case_match_check_1 is False:  #137 (line in Coconut source)
                    if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #137 (line in Coconut source)
                        if TYPE_CHECKING:  #137 (line in Coconut source)
                            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #137 (line in Coconut source)
                            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #137 (line in Coconut source)
                            _coconut_match_set_name_constructor = _coconut.unmatched  #137 (line in Coconut source)
                            constructor = _coconut.unmatched  #137 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 1):  #137 (line in Coconut source)
                            _coconut_match_set_name_constructor = _coconut_case_match_to_1[0]  #137 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #137 (line in Coconut source)
                        if _coconut_case_match_check_1:  #137 (line in Coconut source)
                            constructor = _coconut_match_set_name_constructor  #137 (line in Coconut source)
                        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #137 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (constructor,)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #137 (line in Coconut source)
                    if _coconut_case_match_check_1 is True:  #137 (line in Coconut source)
                        return _coconut_tail_call_of(_several)(constructor, tuple(field_types(constructor, args).values()))  #138 (line in Coconut source)
                if _coconut_case_match_check_1 is False:  #139 (line in Coconut source)
                    if TYPE_CHECKING:  #139 (line in Coconut source)
                        _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #139 (line in Coconut source)
                        _coconut_match_set_name_several = _coconut.unmatched  #139 (line in Coconut source)
                        several = _coconut.unmatched  #139 (line in Coconut source)
                    _coconut_match_set_name_several = _coconut_case_match_to_1  #139 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #139 (line in Coconut source)
                    if _coconut_case_match_check_1:  #139 (line in Coconut source)
                        several = _coconut_match_set_name_several  #139 (line in Coconut source)
                    if _coconut_case_match_check_1 and not (all((constructor._fields == () for constructor in several))):  #139 (line in Coconut source)
                        _coconut_case_match_check_1 = False  #139 (line in Coconut source)

                    if _coconut_case_match_check_1 is True:  #139 (line in Coconut source)
                        if TYPE_CHECKING:  #139 (line in Coconut source)
                            assert all((constructor._fields == () for constructor in several))  #139 (line in Coconut source)
                        return _coconut_tail_call_of(Just)(_choice(origin, several))  #140 (line in Coconut source)
                return nothing  #141 (line in Coconut source)



        if _coconut_match_check_0 is False:  #107 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _atom_of', _coconut_match_args, _coconut_match_kwargs)  #107 (line in Coconut source)




@_coconut_tco  #144 (line in Coconut source)
def _changing(func: _coconut.typing.Callable[[T.Any], T.Any], inner: Reader) -> Reader:  #144 (line in Coconut source)
    return _coconut_tail_call_of(inner._replace)(readerRead=lambda old, s: inner.readerRead(old, s).__fmap__(func))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changing)  #144 (line in Coconut source)


def _choice(union_: T.Any, constructors: T.Tuple[T.Any, ...]) -> Reader:  #148 (line in Coconut source)
    """One of a union's constructors, by the start of its name."""  #149 (line in Coconut source)
    _coconut_where_choices_0 = [  #151 (line in Coconut source)
        (constructor.__name__.lower(), constructor()) for constructor in constructors]  #152 (line in Coconut source)

    def _coconut_where_names_0(found: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, T.Any])]) -> str:  #155 (line in Coconut source)
        return " ".join([name for name, _ in found])  #155 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_names_0, None, lambda: {"_coconut": lambda: _coconut, "str": lambda: str, "T": lambda: T})  #155 (line in Coconut source)


    @_coconut_tco  #157 (line in Coconut source)
    def _coconut_where_choose_0(_old: T.Any, s: str) -> Either[str, T.Any]:  #157 (line in Coconut source)
        word = s.lower()  #158 (line in Coconut source)
        found = [choice for choice in _coconut_where_choices_0 if choice[0].startswith(word)]  #159 (line in Coconut source)
        _coconut_case_match_to_2 = [choice for choice in found if choice[0] == word] or found  #160 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #161 (line in Coconut source)
        if not TYPE_CHECKING:  #161 (line in Coconut source)
            _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_2) if (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0)) else -1  #161 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 0:  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #161 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #161 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 0):  #161 (line in Coconut source)
                _coconut_case_match_check_2 = True  #161 (line in Coconut source)
            if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #161 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #161 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #161 (line in Coconut source)
            return _coconut_tail_call_of(Left)(  #162 (line in Coconut source)
                f"Could not read {show(word)}, expected one of: {_coconut_where_names_0(_coconut_where_choices_0)}")  #163 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #165 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #165 (line in Coconut source)
                if TYPE_CHECKING:  #165 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #165 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #165 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #165 (line in Coconut source)
                    x = _coconut.unmatched  #165 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 1):  #165 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_case_match_to_2[0]  #165 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2):  #165 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[1]  #165 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #165 (line in Coconut source)
                if _coconut_case_match_check_2:  #165 (line in Coconut source)
                    x = _coconut_match_set_name_x  #165 (line in Coconut source)
                if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #165 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [(_, x)]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #165 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #165 (line in Coconut source)
                return _coconut_tail_call_of(Right)(x)  #166 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #167 (line in Coconut source)
            if TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #167 (line in Coconut source)
            several = _coconut_case_match_to_2  #167 (line in Coconut source)
            return _coconut_tail_call_of(Left)(  #168 (line in Coconut source)
                f"Ambiguous read for {show(word)}, could be any of: {_coconut_where_names_0(several)}")  #169 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_choose_0, None, lambda: {"T": lambda: T, "str": lambda: str, "Either": lambda: Either})  #157 (line in Coconut source)


    return Reader(union_.__name__.upper(), _coconut_where_choose_0)  #150 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_choice)  #148 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def _several(make: T.Any, types: T.Tuple[T.Any, ...]) -> Maybe[Reader]:  #173 (line in Coconut source)
    """Several values, with commas between them."""  #174 (line in Coconut source)
    found = [*map(_atom, types),]  #175 (line in Coconut source)
    if nothing in found:  #176 (line in Coconut source)
        return nothing  #177 (line in Coconut source)
    readers: _coconut.typing.Sequence[Reader] = [inner.x for inner in found if (isinstance)(inner, Just)]  #178 (line in Coconut source)
    parts = [inner.readerParts for inner in readers]  #179 (line in Coconut source)
    ends = [*scan((_coconut.operator.add), parts, 0),]  #180 (line in Coconut source)

    @_coconut_tco  #182 (line in Coconut source)
    def read_all(_old: T.Any, s: str) -> Either[str, T.Any]:  #182 (line in Coconut source)
        # (one value can have commas in it)
        pieces = s.split(",") if sum(parts) != 1 else [s,]  #184 (line in Coconut source)
        if len(pieces) != sum(parts):  #185 (line in Coconut source)
            return _coconut_tail_call_of(Left)("Incorrect number of commas for fields")  #186 (line in Coconut source)
        if TYPE_CHECKING:  #187 (line in Coconut source)
            _coconut_lambda_0 = (lambda xs: (make(*xs)))  #196 (line in Coconut source)
        else:  #187 (line in Coconut source)
            @_coconut_tco  #187 (line in Coconut source)
            def _coconut_lambda_0(xs):  #196 (line in Coconut source)
                return _coconut_tail_call_of(make)(*xs)  #196 (line in Coconut source)

        return _coconut_tail_call_of(reduce(  #187 (line in Coconut source)
            lambda so_far, x: so_far.__bind__(  #188 (line in Coconut source)
                lambda xs: x.__fmap__(lambda y: (*xs, y))), (  #189 (line in Coconut source)
                inner.readerRead(None, ",".join(pieces[start:end]))  #192 (line in Coconut source)
                for inner, start, end in zip(readers, ends, ends[1:])),  #193 (line in Coconut source)
            Right(())  #195 (line in Coconut source)
            ).__fmap__)(((lambda xs: (make(*xs))) if TYPE_CHECKING else _coconut_lambda_0))  #196 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(read_all, None, lambda: {"T": lambda: T, "str": lambda: str, "Either": lambda: Either})  #182 (line in Coconut source)


    return _coconut_tail_call_of(Just)(Reader(  #198 (line in Coconut source)
        ",".join([_coconut_comp_inner.readerHelp for _coconut_comp_inner in readers]),  #199 (line in Coconut source)
        read_all,  #200 (line in Coconut source)
        [inner.readerBool for inner in readers] == [True,],  #201 (line in Coconut source)
        sum(parts)))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_several)  #173 (line in Coconut source)


__all__ = [  #206 (line in Coconut source)
    "Reader",  #207 (line in Coconut source)
    "reader"]  #208 (line in Coconut source)
