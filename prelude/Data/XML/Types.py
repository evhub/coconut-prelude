#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x180b536c

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../prelude-source/Data/XML/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.XML.Types (the xml-types package): what XML is made of, with references to
entities left as they are. Most programs want Text.XML's simpler types instead.

A Name can be given as a str wherever a function takes one, as "p", or, with its
namespace, as "{http://www.w3.org/1999/xhtml}p"; and it's equal to that str.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import fmap  #11 (line in Coconut source)
from prelude.base.deriving import deriving  #12 (line in Coconut source)
from prelude.base.deriving import Ord  #12 (line in Coconut source)
from prelude.base.deriving import Read  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import maybe  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)


if TYPE_CHECKING:  #16 (line in Coconut source)
    class _coconut_data_fields_Name(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.NamedTuple("Name", [("nameLocalName", 'str'), ("nameNamespace", 'Maybe[str]'), ("namePrefix", 'Maybe[str]')])):  #16 (line in Coconut source)
        pass  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    _coconut_data_fields_Name = _coconut.NamedTuple("Name", [("nameLocalName", 'str'), ("nameNamespace", 'Maybe[str]'), ("namePrefix", 'Maybe[str]')])  #16 (line in Coconut source)
class Name(_coconut_data_fields_Name):  #16 (line in Coconut source)
    """
    data Name = Name {nameLocalName :: Text, nameNamespace :: Maybe Text, namePrefix :: Maybe Text}
    -- the prefix is only how the namespace was written, so names that
    --  differ only in that are equal
    """  #25 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('nameLocalName', 'nameNamespace', 'namePrefix')  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        nameLocalName: str  #16 (line in Coconut source)
        nameNamespace: Maybe[str]  #16 (line in Coconut source)
        namePrefix: Maybe[str]  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nameLocalName, nameNamespace, namePrefix,) = _coconut.data_field_getters(3)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)
    def __new__(cls,  #16 (line in Coconut source)
        nameLocalName: str,  #17 (line in Coconut source)
        nameNamespace: Maybe[str]=nothing,  #18 (line in Coconut source)
        namePrefix: Maybe[str]=nothing):  #19 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (nameLocalName, nameNamespace, namePrefix))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #16 (line in Coconut source)
        _field_defaults = {"nameNamespace": __new__.__defaults__[0], "namePrefix": __new__.__defaults__[1]}  #16 (line in Coconut source)

    @staticmethod  #26 (line in Coconut source)
    @_coconut_tco  #27 (line in Coconut source)
    def __fromString__(s: str) -> Name:  #27 (line in Coconut source)
        return _coconut_tail_call_of(toName)(s)  #27 (line in Coconut source)


    @property  #29 (line in Coconut source)
    @_coconut_tco  #30 (line in Coconut source)
    def clark(self) -> str:  #30 (line in Coconut source)
        """The name as a str, with its namespace in braces."""  #31 (line in Coconut source)
        return _coconut_tail_call_of(maybe)(  #32 (line in Coconut source)
            self.nameLocalName,  #33 (line in Coconut source)
            lambda namespace: f"{{{namespace}}}{self.nameLocalName}",  #34 (line in Coconut source)
            self.nameNamespace)  #35 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #38 (line in Coconut source)
        return self.clark == (other.clark if (_coconut.isinstance)(other, Name) else other)  #39 (line in Coconut source)


    def __ne__(self, other: object) -> bool:  #41 (line in Coconut source)
        return not self == other  #41 (line in Coconut source)


    def __hash__(self) -> int:  #43 (line in Coconut source)
        return hash(self.clark)  #43 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #45 (line in Coconut source)
        return _sort_key(self) < _sort_key(toName(other))  #45 (line in Coconut source)

    def __le__(self, other: T.Any) -> bool:  #46 (line in Coconut source)
        return _sort_key(self) <= _sort_key(toName(other))  #46 (line in Coconut source)

    def __gt__(self, other: T.Any) -> bool:  #47 (line in Coconut source)
        return _sort_key(self) > _sort_key(toName(other))  #47 (line in Coconut source)

    def __ge__(self, other: T.Any) -> bool:  #48 (line in Coconut source)
        return _sort_key(self) >= _sort_key(toName(other))  #48 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nameLocalName', 'nameNamespace', 'namePrefix'))  #48 (line in Coconut source)

def _sort_key(name: Name) -> (_coconut.typing.Tuple[str, str]):  #51 (line in Coconut source)
    return (maybe("", lambda uri: "x" + uri, name.nameNamespace), name.nameLocalName)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sort_key)  #51 (line in Coconut source)


if TYPE_CHECKING:  #56 (line in Coconut source)
    def toName(name: _coconut.typing.Union[Name, str]) -> Name:  #56 (line in Coconut source)
        """
    toName :: String -> Name
    -- what Haskell does to a string literal that's used as a Name; names
    --  stay as they are
    """  #56 (line in Coconut source)

        if _coconut.isinstance(name, Name):  #63 (line in Coconut source)
            _coconut_case_name_0 = name  #63 (line in Coconut source)
            return _coconut_case_name_0  #63 (line in Coconut source)
        if not name.startswith("{"):  #64 (line in Coconut source)
            return Name(name)  #64 (line in Coconut source)
        namespace, brace, local = name[1:].partition("}")  #66 (line in Coconut source)
        if not brace:  #67 (line in Coconut source)
            raise ValueError(f"Invalid Clark notation: {name!r}")  #68 (line in Coconut source)
        return Name(local, Just(namespace))  #69 (line in Coconut source)


else:  #56 (line in Coconut source)
    @_coconut_match_params('0 name', {"name": '_coconut.typing.Union[Name, str]', "return": 'Name'})  #56 (line in Coconut source)
    def toName(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #56 (line in Coconut source)
        """
    toName :: String -> Name
    -- what Haskell does to a string literal that's used as a Name; names
    --  stay as they are
    """  #56 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #56 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #56 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #56 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #56 (line in Coconut source)
        if not _coconut_match_check_0:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #63 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #63 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, Name):  #63 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_0  #63 (line in Coconut source)
                    if not _coconut_match_kwargs:  #63 (line in Coconut source)
                        _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                name = _coconut_match_set_name_name  #63 (line in Coconut source)

                return name  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #64 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #64 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_1  #64 (line in Coconut source)
                if not _coconut_match_kwargs:  #64 (line in Coconut source)
                    _coconut_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)
                name = _coconut_match_set_name_name  #64 (line in Coconut source)
                if not name.startswith("{"):  #64 (line in Coconut source)

                    return Name(name)  #64 (line in Coconut source)
                else:  #64 (line in Coconut source)
                    _coconut_match_check_0 = False  #64 (line in Coconut source)

        if not _coconut_match_check_0:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #65 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #65 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_2  #65 (line in Coconut source)
                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                    _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                name = _coconut_match_set_name_name  #65 (line in Coconut source)

                namespace, brace, local = name[1:].partition("}")  #66 (line in Coconut source)
                if not brace:  #67 (line in Coconut source)
                    raise ValueError(f"Invalid Clark notation: {name!r}")  #68 (line in Coconut source)
                return Name(local, Just(namespace))  #69 (line in Coconut source)



        if _coconut_match_check_0 is False:  #56 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toName', _coconut_match_args, _coconut_match_kwargs)  #56 (line in Coconut source)




@deriving(Ord, Read)  #72 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Content'))  #73 (line in Coconut source)
class _coconut_union_Content(_coconut.union_base):  #73 (line in Coconut source)
    """
    data Content = ContentText Text | ContentEntity Text
    -- text, or the name of an entity that it's not known what it stands for
    """  #77 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    if TYPE_CHECKING:  #73 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ContentText], _coconut.typing.Type[ContentEntity]], ...]]'  #73 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Content]]'  #73 (line in Coconut source)
    else:  #73 (line in Coconut source)
        _coconut_union_variants = ('ContentText', 'ContentEntity')  #73 (line in Coconut source)
class ContentText(_coconut_union_Content, _coconut.NamedTuple("ContentText", [("text", 'str')]), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('text',)  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        text: str  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #78 (line in Coconut source)
class ContentEntity(_coconut_union_Content, _coconut.NamedTuple("ContentEntity", [("name", 'str')]), _coconut.union_variant):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('name',)  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        name: str  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #79 (line in Coconut source)


if TYPE_CHECKING:  #73 (line in Coconut source)
    Content: _coconut.typing.TypeAlias = ContentText | ContentEntity  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    _coconut_union_Content.__union_variants__ = (ContentText, ContentEntity)  #73 (line in Coconut source)
    _coconut_union_Content.__union__ = _coconut_union_Content  #73 (line in Coconut source)
    Content = _coconut_union_Content  #73 (line in Coconut source)

@deriving(Ord, Read)  #82 (line in Coconut source)
class Instruction(_coconut.NamedTuple("Instruction", [("instructionTarget", 'str'), ("instructionData", 'str')])):  #83 (line in Coconut source)
    """
    data Instruction = Instruction {instructionTarget :: Text, instructionData :: Text}
    -- <?target data?>
    """  #87 (line in Coconut source)


    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('instructionTarget', 'instructionData')  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        instructionTarget: str  #83 (line in Coconut source)
        instructionData: str  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (instructionTarget, instructionData,) = _coconut.data_field_getters(2)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('instructionTarget', 'instructionData'))  #83 (line in Coconut source)

@deriving(Ord, Read)  #90 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Miscellaneous'))  #91 (line in Coconut source)
class _coconut_union_Miscellaneous(_coconut.union_base):  #91 (line in Coconut source)
    """
    data Miscellaneous = MiscInstruction Instruction | MiscComment Text
    -- what can be outside of the root element
    """  #95 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    if TYPE_CHECKING:  #91 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[MiscInstruction], _coconut.typing.Type[MiscComment]], ...]]'  #91 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Miscellaneous]]'  #91 (line in Coconut source)
    else:  #91 (line in Coconut source)
        _coconut_union_variants = ('MiscInstruction', 'MiscComment')  #91 (line in Coconut source)
class MiscInstruction(_coconut_union_Miscellaneous, _coconut.NamedTuple("MiscInstruction", [("instruction", 'Instruction')]), _coconut.union_variant):  #96 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('instruction',)  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        instruction: Instruction  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (instruction,) = _coconut.data_field_getters(1)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('instruction',))  #96 (line in Coconut source)
class MiscComment(_coconut_union_Miscellaneous, _coconut.NamedTuple("MiscComment", [("comment", 'str')]), _coconut.union_variant):  #97 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('comment',)  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        comment: str  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (comment,) = _coconut.data_field_getters(1)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('comment',))  #97 (line in Coconut source)


if TYPE_CHECKING:  #91 (line in Coconut source)
    Miscellaneous: _coconut.typing.TypeAlias = MiscInstruction | MiscComment  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    _coconut_union_Miscellaneous.__union_variants__ = (MiscInstruction, MiscComment)  #91 (line in Coconut source)
    _coconut_union_Miscellaneous.__union__ = _coconut_union_Miscellaneous  #91 (line in Coconut source)
    Miscellaneous = _coconut_union_Miscellaneous  #91 (line in Coconut source)

@deriving(Ord, Read)  #100 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ExternalID'))  #101 (line in Coconut source)
class _coconut_union_ExternalID(_coconut.union_base):  #101 (line in Coconut source)
    """
    data ExternalID = SystemID Text | PublicID Text Text
    """  #104 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    if TYPE_CHECKING:  #101 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SystemID], _coconut.typing.Type[PublicID]], ...]]'  #101 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ExternalID]]'  #101 (line in Coconut source)
    else:  #101 (line in Coconut source)
        _coconut_union_variants = ('SystemID', 'PublicID')  #101 (line in Coconut source)
class SystemID(_coconut_union_ExternalID, _coconut.NamedTuple("SystemID", [("uri", 'str')]), _coconut.union_variant):  #105 (line in Coconut source)
    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ('uri',)  #105 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        uri: str  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (uri,) = _coconut.data_field_getters(1)  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('uri',))  #105 (line in Coconut source)
class PublicID(_coconut_union_ExternalID, _coconut.NamedTuple("PublicID", [("public", 'str'), ("uri", 'str')]), _coconut.union_variant):  #106 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('public', 'uri')  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        public: str  #106 (line in Coconut source)
        uri: str  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (public, uri,) = _coconut.data_field_getters(2)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('public', 'uri'))  #106 (line in Coconut source)


if TYPE_CHECKING:  #101 (line in Coconut source)
    ExternalID: _coconut.typing.TypeAlias = SystemID | PublicID  #101 (line in Coconut source)
else:  #101 (line in Coconut source)
    _coconut_union_ExternalID.__union_variants__ = (SystemID, PublicID)  #101 (line in Coconut source)
    _coconut_union_ExternalID.__union__ = _coconut_union_ExternalID  #101 (line in Coconut source)
    ExternalID = _coconut_union_ExternalID  #101 (line in Coconut source)

@deriving(Ord, Read)  #109 (line in Coconut source)
class Doctype(_coconut.NamedTuple("Doctype", [("doctypeName", 'str'), ("doctypeID", 'Maybe[ExternalID]')])):  #110 (line in Coconut source)
    """
    data Doctype = Doctype {doctypeName :: Text, doctypeID :: Maybe ExternalID}
    """  #113 (line in Coconut source)


    __slots__ = ()  #110 (line in Coconut source)
    _coconut_is_data = True  #110 (line in Coconut source)
    __match_args__ = ('doctypeName', 'doctypeID')  #110 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #110 (line in Coconut source)
    def __eq__(self, other):  #110 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #110 (line in Coconut source)
    def __hash__(self):  #110 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        doctypeName: str  #110 (line in Coconut source)
        doctypeID: Maybe[ExternalID]  #110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #110 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #110 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (doctypeName, doctypeID,) = _coconut.data_field_getters(2)  #110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #110 (line in Coconut source)
    def __new__(cls, doctypeName: str, doctypeID: Maybe[ExternalID]=nothing):  #110 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (doctypeName, doctypeID))  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #110 (line in Coconut source)
        _field_defaults = {"doctypeID": __new__.__defaults__[0]}  #110 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('doctypeName', 'doctypeID'))  #110 (line in Coconut source)

@deriving(Ord, Read)  #116 (line in Coconut source)
class Prologue(_coconut.NamedTuple("Prologue", [("prologueBefore", '_coconut.typing.Sequence[Miscellaneous]'), ("prologueDoctype", 'Maybe[Doctype]'), ("prologueAfter", '_coconut.typing.Sequence[Miscellaneous]')])):  #117 (line in Coconut source)
    """
    data Prologue = Prologue {prologueBefore :: [Miscellaneous], prologueDoctype :: Maybe Doctype, prologueAfter :: [Miscellaneous]}
    """  #124 (line in Coconut source)


    #: an element's attributes, in order
    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ('prologueBefore', 'prologueDoctype', 'prologueAfter')  #117 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    def __eq__(self, other):  #117 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        prologueBefore: _coconut.typing.Sequence[Miscellaneous]  #117 (line in Coconut source)
        prologueDoctype: Maybe[Doctype]  #117 (line in Coconut source)
        prologueAfter: _coconut.typing.Sequence[Miscellaneous]  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #117 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prologueBefore, prologueDoctype, prologueAfter,) = _coconut.data_field_getters(3)  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)
    def __new__(cls,  #117 (line in Coconut source)
        prologueBefore: _coconut.typing.Sequence[Miscellaneous]=(),  #118 (line in Coconut source)
        prologueDoctype: Maybe[Doctype]=nothing,  #119 (line in Coconut source)
        prologueAfter: _coconut.typing.Sequence[Miscellaneous]=()):  #120 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (prologueBefore, prologueDoctype, prologueAfter))  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #117 (line in Coconut source)
        _field_defaults = {"prologueBefore": __new__.__defaults__[0], "prologueDoctype": __new__.__defaults__[1], "prologueAfter": __new__.__defaults__[2]}  #117 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prologueBefore', 'prologueDoctype', 'prologueAfter'))  #117 (line in Coconut source)

if TYPE_CHECKING:  #128 (line in Coconut source)
    Attributes = _coconut.TypeAliasType("Attributes", '_coconut.typing.Sequence[(_coconut.typing.Tuple[Name, _coconut.typing.Sequence[Content]])]')  # type: _coconut.typing.TypeAlias  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    Attributes = _coconut_type_alias('Attributes', '_coconut.typing.Sequence[(_coconut.typing.Tuple[Name, _coconut.typing.Sequence[Content]])]', _coconut.globals())  #128 (line in Coconut source)



@deriving(Ord, Read)  #131 (line in Coconut source)
class Element(_coconut.NamedTuple("Element", [("elementName", 'Name'), ("elementAttributes", 'Attributes'), ("elementNodes", '_coconut.typing.Sequence[Node]')])):  #132 (line in Coconut source)
    """
    data Element = Element {elementName :: Name, elementAttributes :: [(Name, [Content])], elementNodes :: [Node]}
    """  #139 (line in Coconut source)


    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ('elementName', 'elementAttributes', 'elementNodes')  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        elementName: Name  #132 (line in Coconut source)
        elementAttributes: Attributes  #132 (line in Coconut source)
        elementNodes: _coconut.typing.Sequence[Node]  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #132 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #132 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #132 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elementName, elementAttributes, elementNodes,) = _coconut.data_field_getters(3)  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #132 (line in Coconut source)
    def __new__(cls,  #132 (line in Coconut source)
        elementName: Name,  #133 (line in Coconut source)
        elementAttributes: Attributes=(),  #134 (line in Coconut source)
        elementNodes: _coconut.typing.Sequence[Node]=()):  #135 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (elementName, elementAttributes, elementNodes))  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #132 (line in Coconut source)
        _field_defaults = {"elementAttributes": __new__.__defaults__[0], "elementNodes": __new__.__defaults__[1]}  #132 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elementName', 'elementAttributes', 'elementNodes'))  #132 (line in Coconut source)

@deriving(Ord, Read)  #142 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Node'))  #143 (line in Coconut source)
class _coconut_union_Node(_coconut.union_base):  #143 (line in Coconut source)
    """
    data Node = NodeElement Element | NodeInstruction Instruction | NodeContent Content | NodeComment Text
    """  #146 (line in Coconut source)
    __slots__ = ()  #143 (line in Coconut source)
    if TYPE_CHECKING:  #143 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NodeElement], _coconut.typing.Type[NodeInstruction], _coconut.typing.Type[NodeContent], _coconut.typing.Type[NodeComment]], ...]]'  #143 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Node]]'  #143 (line in Coconut source)
    else:  #143 (line in Coconut source)
        _coconut_union_variants = ('NodeElement', 'NodeInstruction', 'NodeContent', 'NodeComment')  #143 (line in Coconut source)
class NodeElement(_coconut_union_Node, _coconut.NamedTuple("NodeElement", [("element", 'Element')]), _coconut.union_variant):  #147 (line in Coconut source)
    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('element',)  #147 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        element: Element  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (element,) = _coconut.data_field_getters(1)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('element',))  #147 (line in Coconut source)
class NodeInstruction(_coconut_union_Node, _coconut.NamedTuple("NodeInstruction", [("instruction", 'Instruction')]), _coconut.union_variant):  #148 (line in Coconut source)
    __slots__ = ()  #148 (line in Coconut source)
    _coconut_is_data = True  #148 (line in Coconut source)
    __match_args__ = ('instruction',)  #148 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #148 (line in Coconut source)
    def __eq__(self, other):  #148 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #148 (line in Coconut source)
    def __hash__(self):  #148 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #148 (line in Coconut source)
    if not TYPE_CHECKING:  #148 (line in Coconut source)
        instruction: Instruction  #148 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #148 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #148 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #148 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #148 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #148 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (instruction,) = _coconut.data_field_getters(1)  #148 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #148 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('instruction',))  #148 (line in Coconut source)
class NodeContent(_coconut_union_Node, _coconut.NamedTuple("NodeContent", [("content", 'Content')]), _coconut.union_variant):  #149 (line in Coconut source)
    __slots__ = ()  #149 (line in Coconut source)
    _coconut_is_data = True  #149 (line in Coconut source)
    __match_args__ = ('content',)  #149 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #149 (line in Coconut source)
    def __eq__(self, other):  #149 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #149 (line in Coconut source)
    def __hash__(self):  #149 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #149 (line in Coconut source)
    if not TYPE_CHECKING:  #149 (line in Coconut source)
        content: Content  #149 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #149 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #149 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #149 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #149 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #149 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (content,) = _coconut.data_field_getters(1)  #149 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #149 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('content',))  #149 (line in Coconut source)
class NodeComment(_coconut_union_Node, _coconut.NamedTuple("NodeComment", [("comment", 'str')]), _coconut.union_variant):  #150 (line in Coconut source)
    __slots__ = ()  #150 (line in Coconut source)
    _coconut_is_data = True  #150 (line in Coconut source)
    __match_args__ = ('comment',)  #150 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #150 (line in Coconut source)
    def __eq__(self, other):  #150 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #150 (line in Coconut source)
    def __hash__(self):  #150 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #150 (line in Coconut source)
    if not TYPE_CHECKING:  #150 (line in Coconut source)
        comment: str  #150 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #150 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #150 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #150 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #150 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #150 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (comment,) = _coconut.data_field_getters(1)  #150 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #150 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('comment',))  #150 (line in Coconut source)


if TYPE_CHECKING:  #143 (line in Coconut source)
    Node: _coconut.typing.TypeAlias = NodeElement | NodeInstruction | NodeContent | NodeComment  #143 (line in Coconut source)
else:  #143 (line in Coconut source)
    _coconut_union_Node.__union_variants__ = (NodeElement, NodeInstruction, NodeContent, NodeComment)  #143 (line in Coconut source)
    _coconut_union_Node.__union__ = _coconut_union_Node  #143 (line in Coconut source)
    Node = _coconut_union_Node  #143 (line in Coconut source)

@deriving(Ord, Read)  #153 (line in Coconut source)
class Document(_coconut.NamedTuple("Document", [("documentPrologue", 'Prologue'), ("documentRoot", 'Element'), ("documentEpilogue", '_coconut.typing.Sequence[Miscellaneous]')])):  #154 (line in Coconut source)
    """
    data Document = Document {documentPrologue :: Prologue, documentRoot :: Element, documentEpilogue :: [Miscellaneous]}
    """  #161 (line in Coconut source)


    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ('documentPrologue', 'documentRoot', 'documentEpilogue')  #154 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        documentPrologue: Prologue  #154 (line in Coconut source)
        documentRoot: Element  #154 (line in Coconut source)
        documentEpilogue: _coconut.typing.Sequence[Miscellaneous]  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (documentPrologue, documentRoot, documentEpilogue,) = _coconut.data_field_getters(3)  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)
    def __new__(cls,  #154 (line in Coconut source)
        documentPrologue: Prologue,  #155 (line in Coconut source)
        documentRoot: Element,  #156 (line in Coconut source)
        documentEpilogue: _coconut.typing.Sequence[Miscellaneous]=()):  #157 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (documentPrologue, documentRoot, documentEpilogue))  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #154 (line in Coconut source)
        _field_defaults = {"documentEpilogue": __new__.__defaults__[0]}  #154 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('documentPrologue', 'documentRoot', 'documentEpilogue'))  #154 (line in Coconut source)

class _coconut_union_Event(_coconut.union_base):  #164 (line in Coconut source)
    """
    data Event
        = EventBeginDocument
        | EventEndDocument
        | EventBeginDoctype Text (Maybe ExternalID)
        | EventEndDoctype
        | EventInstruction Instruction
        | EventBeginElement Name [(Name, [Content])]
        | EventEndElement Name
        | EventContent Content
        | EventComment Text
        | EventCDATA Text
    -- a piece of a document that's read or written as a stream
    """  #178 (line in Coconut source)
    __slots__ = ()  #164 (line in Coconut source)
    if TYPE_CHECKING:  #164 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[EventBeginDocument], _coconut.typing.Type[EventEndDocument], _coconut.typing.Type[EventBeginDoctype], _coconut.typing.Type[EventEndDoctype], _coconut.typing.Type[EventInstruction], _coconut.typing.Type[EventBeginElement], _coconut.typing.Type[EventEndElement], _coconut.typing.Type[EventContent], _coconut.typing.Type[EventComment], _coconut.typing.Type[EventCDATA]], ...]]'  #164 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Event]]'  #164 (line in Coconut source)
    else:  #164 (line in Coconut source)
        _coconut_union_variants = ('EventBeginDocument', 'EventEndDocument', 'EventBeginDoctype', 'EventEndDoctype', 'EventInstruction', 'EventBeginElement', 'EventEndElement', 'EventContent', 'EventComment', 'EventCDATA')  #164 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Event = _coconut.class_named(_coconut_py_str('Event'))(_coconut_union_Event)  #164 (line in Coconut source)
class EventBeginDocument(_coconut_union_Event, _coconut.collections.namedtuple("EventBeginDocument", ()), _coconut.union_variant):  #179 (line in Coconut source)
    __slots__ = ()  #179 (line in Coconut source)
    _coconut_is_data = True  #179 (line in Coconut source)
    __match_args__ = ()  #179 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #179 (line in Coconut source)
    def __eq__(self, other):  #179 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #179 (line in Coconut source)
    def __hash__(self):  #179 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #179 (line in Coconut source)
    if not TYPE_CHECKING:  #179 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #179 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #179 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #179 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #179 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #179 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #179 (line in Coconut source)

class EventEndDocument(_coconut_union_Event, _coconut.collections.namedtuple("EventEndDocument", ()), _coconut.union_variant):  #180 (line in Coconut source)
    __slots__ = ()  #180 (line in Coconut source)
    _coconut_is_data = True  #180 (line in Coconut source)
    __match_args__ = ()  #180 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #180 (line in Coconut source)
    def __eq__(self, other):  #180 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #180 (line in Coconut source)
    def __hash__(self):  #180 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #180 (line in Coconut source)
    if not TYPE_CHECKING:  #180 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #180 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #180 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #180 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #180 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #180 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #180 (line in Coconut source)

class EventBeginDoctype(_coconut_union_Event, _coconut.NamedTuple("EventBeginDoctype", [("name", 'str'), ("external", 'Maybe[ExternalID]')]), _coconut.union_variant):  #181 (line in Coconut source)
    __slots__ = ()  #181 (line in Coconut source)
    _coconut_is_data = True  #181 (line in Coconut source)
    __match_args__ = ('name', 'external')  #181 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #181 (line in Coconut source)
    def __eq__(self, other):  #181 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #181 (line in Coconut source)
    def __hash__(self):  #181 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        name: str  #181 (line in Coconut source)
        external: Maybe[ExternalID]  #181 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #181 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #181 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #181 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #181 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #181 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, external,) = _coconut.data_field_getters(2)  #181 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #181 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'external'))  #181 (line in Coconut source)
class EventEndDoctype(_coconut_union_Event, _coconut.collections.namedtuple("EventEndDoctype", ()), _coconut.union_variant):  #182 (line in Coconut source)
    __slots__ = ()  #182 (line in Coconut source)
    _coconut_is_data = True  #182 (line in Coconut source)
    __match_args__ = ()  #182 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #182 (line in Coconut source)
    def __eq__(self, other):  #182 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #182 (line in Coconut source)
    def __hash__(self):  #182 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #182 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #182 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #182 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #182 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #182 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #182 (line in Coconut source)

class EventInstruction(_coconut_union_Event, _coconut.NamedTuple("EventInstruction", [("instruction", 'Instruction')]), _coconut.union_variant):  #183 (line in Coconut source)
    __slots__ = ()  #183 (line in Coconut source)
    _coconut_is_data = True  #183 (line in Coconut source)
    __match_args__ = ('instruction',)  #183 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #183 (line in Coconut source)
    def __eq__(self, other):  #183 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #183 (line in Coconut source)
    def __hash__(self):  #183 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        instruction: Instruction  #183 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #183 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #183 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #183 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #183 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #183 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (instruction,) = _coconut.data_field_getters(1)  #183 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #183 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('instruction',))  #183 (line in Coconut source)
class EventBeginElement(_coconut_union_Event, _coconut.NamedTuple("EventBeginElement", [("name", 'Name'), ("attributes", 'Attributes')]), _coconut.union_variant):  #184 (line in Coconut source)
    __slots__ = ()  #184 (line in Coconut source)
    _coconut_is_data = True  #184 (line in Coconut source)
    __match_args__ = ('name', 'attributes')  #184 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #184 (line in Coconut source)
    def __eq__(self, other):  #184 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #184 (line in Coconut source)
    def __hash__(self):  #184 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #184 (line in Coconut source)
    if not TYPE_CHECKING:  #184 (line in Coconut source)
        name: Name  #184 (line in Coconut source)
        attributes: Attributes  #184 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #184 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #184 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #184 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #184 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #184 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, attributes,) = _coconut.data_field_getters(2)  #184 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #184 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'attributes'))  #184 (line in Coconut source)
class EventEndElement(_coconut_union_Event, _coconut.NamedTuple("EventEndElement", [("name", 'Name')]), _coconut.union_variant):  #185 (line in Coconut source)
    __slots__ = ()  #185 (line in Coconut source)
    _coconut_is_data = True  #185 (line in Coconut source)
    __match_args__ = ('name',)  #185 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #185 (line in Coconut source)
    def __eq__(self, other):  #185 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #185 (line in Coconut source)
    def __hash__(self):  #185 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #185 (line in Coconut source)
    if not TYPE_CHECKING:  #185 (line in Coconut source)
        name: Name  #185 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #185 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #185 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #185 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #185 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #185 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #185 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #185 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #185 (line in Coconut source)
class EventContent(_coconut_union_Event, _coconut.NamedTuple("EventContent", [("content", 'Content')]), _coconut.union_variant):  #186 (line in Coconut source)
    __slots__ = ()  #186 (line in Coconut source)
    _coconut_is_data = True  #186 (line in Coconut source)
    __match_args__ = ('content',)  #186 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #186 (line in Coconut source)
    def __eq__(self, other):  #186 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #186 (line in Coconut source)
    def __hash__(self):  #186 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #186 (line in Coconut source)
    if not TYPE_CHECKING:  #186 (line in Coconut source)
        content: Content  #186 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #186 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #186 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #186 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #186 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #186 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (content,) = _coconut.data_field_getters(1)  #186 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #186 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('content',))  #186 (line in Coconut source)
class EventComment(_coconut_union_Event, _coconut.NamedTuple("EventComment", [("comment", 'str')]), _coconut.union_variant):  #187 (line in Coconut source)
    __slots__ = ()  #187 (line in Coconut source)
    _coconut_is_data = True  #187 (line in Coconut source)
    __match_args__ = ('comment',)  #187 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #187 (line in Coconut source)
    def __eq__(self, other):  #187 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #187 (line in Coconut source)
    def __hash__(self):  #187 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #187 (line in Coconut source)
    if not TYPE_CHECKING:  #187 (line in Coconut source)
        comment: str  #187 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #187 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #187 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #187 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #187 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #187 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (comment,) = _coconut.data_field_getters(1)  #187 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #187 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('comment',))  #187 (line in Coconut source)
class EventCDATA(_coconut_union_Event, _coconut.NamedTuple("EventCDATA", [("text", 'str')]), _coconut.union_variant):  #188 (line in Coconut source)
    __slots__ = ()  #188 (line in Coconut source)
    _coconut_is_data = True  #188 (line in Coconut source)
    __match_args__ = ('text',)  #188 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #188 (line in Coconut source)
    def __eq__(self, other):  #188 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #188 (line in Coconut source)
    def __hash__(self):  #188 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #188 (line in Coconut source)
    if not TYPE_CHECKING:  #188 (line in Coconut source)
        text: str  #188 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #188 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #188 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #188 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #188 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #188 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #188 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #188 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #188 (line in Coconut source)


# Finding things in them. Each gives a list, so that they go together with (>=>):


if TYPE_CHECKING:  #164 (line in Coconut source)
    Event: _coconut.typing.TypeAlias = EventBeginDocument | EventEndDocument | EventBeginDoctype | EventEndDoctype | EventInstruction | EventBeginElement | EventEndElement | EventContent | EventComment | EventCDATA  #164 (line in Coconut source)
else:  #164 (line in Coconut source)
    _coconut_union_Event.__union_variants__ = (EventBeginDocument, EventEndDocument, EventBeginDoctype, EventEndDoctype, EventInstruction, EventBeginElement, EventEndElement, EventContent, EventComment, EventCDATA)  #164 (line in Coconut source)
    _coconut_union_Event.__union__ = _coconut_union_Event  #164 (line in Coconut source)
    Event = _coconut_union_Event  #164 (line in Coconut source)

def isElement(node: Node) -> T.List[Element]:  #194 (line in Coconut source)
    """
    isElement :: Node -> [Element]
    """  #197 (line in Coconut source)
    return [node.element,] if (_coconut.isinstance)(node, NodeElement) else []  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isElement)  #194 (line in Coconut source)


def isInstruction(node: Node) -> T.List[Instruction]:  #201 (line in Coconut source)
    """
    isInstruction :: Node -> [Instruction]
    """  #204 (line in Coconut source)
    return [node.instruction,] if (_coconut.isinstance)(node, NodeInstruction) else []  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isInstruction)  #201 (line in Coconut source)


def isContent(node: Node) -> T.List[Content]:  #208 (line in Coconut source)
    """
    isContent :: Node -> [Content]
    """  #211 (line in Coconut source)
    return [node.content,] if (_coconut.isinstance)(node, NodeContent) else []  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isContent)  #208 (line in Coconut source)


def isComment(node: Node) -> T.List[str]:  #215 (line in Coconut source)
    """
    isComment :: Node -> [Text]
    """  #218 (line in Coconut source)
    return [node.comment,] if (_coconut.isinstance)(node, NodeComment) else []  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isComment)  #215 (line in Coconut source)


def isNamed(name: _coconut.typing.Union[Name, str], element: Element) -> T.List[Element]:  #222 (line in Coconut source)
    """
    isNamed :: Name -> Element -> [Element]
    """  #225 (line in Coconut source)
    return [element,] if element.elementName == name else []  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNamed)  #222 (line in Coconut source)


def elementChildren(element: Element) -> T.List[Element]:  #229 (line in Coconut source)
    """
    elementChildren :: Element -> [Element]
    """  #232 (line in Coconut source)
    return [child for node in element.elementNodes for child in isElement(node)]  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementChildren)  #229 (line in Coconut source)


def elementContent(element: Element) -> T.List[Content]:  #236 (line in Coconut source)
    """
    elementContent :: Element -> [Content]
    """  #239 (line in Coconut source)
    return [content for node in element.elementNodes for content in isContent(node)]  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementContent)  #236 (line in Coconut source)


def elementText(element: Element) -> T.List[str]:  #243 (line in Coconut source)
    """
    elementText :: Element -> [Text]
    """  #246 (line in Coconut source)
    return [text for content in elementContent(element) for text in _content_text(content)]  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementText)  #243 (line in Coconut source)


def nodeChildren(node: Node) -> T.List[Node]:  #250 (line in Coconut source)
    """
    nodeChildren :: Node -> [Node]
    """  #253 (line in Coconut source)
    return [child for element in isElement(node) for child in element.elementNodes]  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nodeChildren)  #250 (line in Coconut source)


def nodeContent(node: Node) -> T.List[Content]:  #257 (line in Coconut source)
    """
    nodeContent :: Node -> [Content]
    """  #260 (line in Coconut source)
    return [content for element in isElement(node) for content in elementContent(element)]  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nodeContent)  #257 (line in Coconut source)


def nodeText(node: Node) -> T.List[str]:  #264 (line in Coconut source)
    """
    nodeText :: Node -> [Text]
    """  #267 (line in Coconut source)
    return [text for element in isElement(node) for text in elementText(element)]  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nodeText)  #264 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def hasAttribute(name: _coconut.typing.Union[Name, str], element: Element) -> T.List[Element]:  #271 (line in Coconut source)
    """
    hasAttribute :: Name -> Element -> [Element]
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(hasAttributeText)(name, const(True), element)  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasAttribute)  #271 (line in Coconut source)


def hasAttributeText(  #278 (line in Coconut source)
    name: _coconut.typing.Union[Name, str],  #279 (line in Coconut source)
    pred: _coconut.typing.Callable[[str], bool],  #280 (line in Coconut source)
    element: Element  #281 (line in Coconut source)
    ) -> T.List[Element]:  #282 (line in Coconut source)
    """
    hasAttributeText :: Name -> (Text -> Bool) -> Element -> [Element]
    """  #285 (line in Coconut source)
    return [element,] if maybe(False, pred, attributeText(name, element)) else []  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasAttributeText)  #278 (line in Coconut source)


def attributeContent(name: _coconut.typing.Union[Name, str], element: Element) -> Maybe[_coconut.typing.Sequence[Content]]:  #289 (line in Coconut source)
    """
    attributeContent :: Name -> Element -> Maybe [Content]
    """  #292 (line in Coconut source)
    return _coconut_iter_getitem((_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #293 (line in Coconut source)
        (lambda: [Just(value) for key, value in element.elementAttributes if key == name],  #294 (line in Coconut source)
        lambda: [nothing,])))), 0)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attributeContent)  #289 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def attributeText(name: _coconut.typing.Union[Name, str], element: Element) -> Maybe[str]:  #299 (line in Coconut source)
    """
    attributeText :: Name -> Element -> Maybe Text
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_flat, attributeContent(name, element))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attributeText)  #299 (line in Coconut source)


if TYPE_CHECKING:  #306 (line in Coconut source)
    def _content_text(content: Content) -> T.List[str]:  #306 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #306 (line in Coconut source)
            if _coconut.isinstance(content, ContentText) or _coconut.isinstance(content, ContentEntity):  #306 (line in Coconut source)
                pass  #306 (line in Coconut source)
            else:  #306 (line in Coconut source)
                _coconut.match_must_be_total(content)  #306 (line in Coconut source)
        if _coconut.isinstance(content, ContentText):  #308 (line in Coconut source)
            text = content.text  #308 (line in Coconut source)
            return [text,]  #308 (line in Coconut source)
        if _coconut.isinstance(content, ContentEntity):  #309 (line in Coconut source)
            name = content.name  #309 (line in Coconut source)
            return ["&", name, ";"]  #309 (line in Coconut source)


        raise _coconut.NotImplementedError  #306 (line in Coconut source)
else:  #306 (line in Coconut source)
    @_coconut_match_params('1 content', {"content": 'Content', "return": 'T.List[str]'})  #306 (line in Coconut source)
    def _content_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #306 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #306 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #306 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #306 (line in Coconut source)
        if not _coconut_match_check_1:  #308 (line in Coconut source)
            if _coconut_match_args_len == 1:  #308 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #308 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, ContentText):  #308 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, ContentText, 'ContentText', 1)  #308 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #308 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_4[0]  #308 (line in Coconut source)
                        if not _coconut_match_kwargs:  #308 (line in Coconut source)
                            _coconut_match_check_1 = True  #308 (line in Coconut source)
            if _coconut_match_check_1:  #308 (line in Coconut source)
                text = _coconut_match_set_name_text  #308 (line in Coconut source)

                return [text,]  #308 (line in Coconut source)

        if not _coconut_match_check_1:  #309 (line in Coconut source)
            if _coconut_match_args_len == 1:  #309 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #309 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, ContentEntity):  #309 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_5, ContentEntity, 'ContentEntity', 1)  #309 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #309 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_6[0]  #309 (line in Coconut source)
                        if not _coconut_match_kwargs:  #309 (line in Coconut source)
                            _coconut_match_check_1 = True  #309 (line in Coconut source)
            if _coconut_match_check_1:  #309 (line in Coconut source)
                name = _coconut_match_set_name_name  #309 (line in Coconut source)

                return ["&", name, ";"]  #309 (line in Coconut source)



        if _coconut_match_check_1 is False:  #306 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _content_text', _coconut_match_args, _coconut_match_kwargs)  #306 (line in Coconut source)




def _flat(contents: _coconut.typing.Iterable[Content]) -> str:  #312 (line in Coconut source)
    """Contents as text, where an entity is as it's written."""  #313 (line in Coconut source)
    return "".join([piece for content in contents for piece in _content_text(content)])  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat)  #312 (line in Coconut source)


__all__ = [  #317 (line in Coconut source)
    "Name",  #318 (line in Coconut source)
    "toName",  #319 (line in Coconut source)
    "Content",  #320 (line in Coconut source)
    "Instruction",  #321 (line in Coconut source)
    "Miscellaneous",  #322 (line in Coconut source)
    "ExternalID",  #323 (line in Coconut source)
    "Doctype",  #324 (line in Coconut source)
    "Prologue",  #325 (line in Coconut source)
    "Element",  #326 (line in Coconut source)
    "Node",  #327 (line in Coconut source)
    "Document",  #328 (line in Coconut source)
    "Event",  #329 (line in Coconut source)
    "isElement",  #330 (line in Coconut source)
    "isInstruction",  #331 (line in Coconut source)
    "isContent",  #332 (line in Coconut source)
    "isComment",  #333 (line in Coconut source)
    "isNamed",  #334 (line in Coconut source)
    "elementChildren",  #335 (line in Coconut source)
    "elementContent",  #336 (line in Coconut source)
    "elementText",  #337 (line in Coconut source)
    "nodeChildren",  #338 (line in Coconut source)
    "nodeContent",  #339 (line in Coconut source)
    "nodeText",  #340 (line in Coconut source)
    "hasAttribute",  #341 (line in Coconut source)
    "hasAttributeText",  #342 (line in Coconut source)
    "attributeContent",  #343 (line in Coconut source)
    "attributeText",  #344 (line in Coconut source)
    "Attributes",  #345 (line in Coconut source)
    "ContentText",  #346 (line in Coconut source)
    "ContentEntity",  #347 (line in Coconut source)
    "MiscInstruction",  #348 (line in Coconut source)
    "MiscComment",  #349 (line in Coconut source)
    "SystemID",  #350 (line in Coconut source)
    "PublicID",  #351 (line in Coconut source)
    "NodeElement",  #352 (line in Coconut source)
    "NodeInstruction",  #353 (line in Coconut source)
    "NodeContent",  #354 (line in Coconut source)
    "NodeComment",  #355 (line in Coconut source)
    "EventBeginDocument",  #356 (line in Coconut source)
    "EventEndDocument",  #357 (line in Coconut source)
    "EventBeginDoctype",  #358 (line in Coconut source)
    "EventEndDoctype",  #359 (line in Coconut source)
    "EventInstruction",  #360 (line in Coconut source)
    "EventBeginElement",  #361 (line in Coconut source)
    "EventEndElement",  #362 (line in Coconut source)
    "EventContent",  #363 (line in Coconut source)
    "EventComment",  #364 (line in Coconut source)
    "EventCDATA"]  #365 (line in Coconut source)
