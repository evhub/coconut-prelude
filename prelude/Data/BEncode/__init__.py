#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6c570f70

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/BEncode/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.BEncode (the bencode package): the format of BitTorrent's files and
messages, which has ints, bytes, lists, and dictionaries.

    from prelude.Data.BEncode import BDict, BInt, BString, bPack, bRead
    bPack(BDict({"size": BInt(42), "name": BString(b"spam")}))  # b"d4:name4:spam4:sizei42ee"
    bRead(b"i42e")                                              # Just(BInt(42))

Data.BEncode.Reader gets values out of what was read.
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.deriving import deriving  #14 (line in Coconut source)
from prelude.base.deriving import Ord  #14 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.Control.Monad.Combinators import between  #16 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import many_  #17 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import take  #17 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import Parser  #17 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import parseOnly  #17 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import char  #18 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import decimal  #18 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import signed  #18 (line in Coconut source)


@deriving(Ord)  #21 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('BEncode'))  #22 (line in Coconut source)
class _coconut_union_BEncode(_coconut.union_base):  #22 (line in Coconut source)
    """
    data BEncode = BInt Integer | BString ByteString | BList [BEncode] | BDict (Map String BEncode)
    -- the characters of a BDict's keys each stand for one byte
    """  #26 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    if TYPE_CHECKING:  #22 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[BInt], _coconut.typing.Type[BString], _coconut.typing.Type[BList], _coconut.typing.Type[BDict]], ...]]'  #22 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_BEncode]]'  #22 (line in Coconut source)
    else:  #22 (line in Coconut source)
        _coconut_union_variants = ('BInt', 'BString', 'BList', 'BDict')  #22 (line in Coconut source)
class BInt(_coconut_union_BEncode, _coconut.NamedTuple("BInt", [("number", 'int')]), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('number',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        number: int  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #27 (line in Coconut source)
class BString(_coconut_union_BEncode, _coconut.NamedTuple("BString", [("string", 'bytes')]), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('string',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        string: bytes  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (string,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('string',))  #28 (line in Coconut source)
class BList(_coconut_union_BEncode, _coconut.NamedTuple("BList", [("elements", '_coconut.typing.Sequence[BEncode]')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('elements',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        elements: _coconut.typing.Sequence[BEncode]  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elements,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elements',))  #29 (line in Coconut source)
class BDict(_coconut_union_BEncode, _coconut.NamedTuple("BDict", [("entries", 'T.Mapping[str, BEncode]')]), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('entries',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        entries: T.Mapping[str, BEncode]  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entries,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entries',))  #30 (line in Coconut source)


if TYPE_CHECKING:  #22 (line in Coconut source)
    BEncode: _coconut.typing.TypeAlias = BInt | BString | BList | BDict  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    _coconut_union_BEncode.__union_variants__ = (BInt, BString, BList, BDict)  #22 (line in Coconut source)
    _coconut_union_BEncode.__union__ = _coconut_union_BEncode  #22 (line in Coconut source)
    BEncode = _coconut_union_BEncode  #22 (line in Coconut source)

if TYPE_CHECKING:  #33 (line in Coconut source)
    def bPack(x: BEncode) -> bytes:  #33 (line in Coconut source)
        """
    bPack :: BEncode -> ByteString
    """  #33 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #33 (line in Coconut source)
            if _coconut.isinstance(x, BInt) or _coconut.isinstance(x, BString) or _coconut.isinstance(x, BList) or _coconut.isinstance(x, BDict):  #33 (line in Coconut source)
                pass  #33 (line in Coconut source)
            else:  #33 (line in Coconut source)
                _coconut.match_must_be_total(x)  #33 (line in Coconut source)
        if _coconut.isinstance(x, BInt):  #38 (line in Coconut source)
            n = x.number  #38 (line in Coconut source)
            return b"i%de" % n  #38 (line in Coconut source)
        if _coconut.isinstance(x, BString):  #39 (line in Coconut source)
            s = x.string  #39 (line in Coconut source)
            return b"%d:%s" % (len(s), s)  #39 (line in Coconut source)
        if _coconut.isinstance(x, BList):  #40 (line in Coconut source)
            xs = x.elements  #40 (line in Coconut source)
            return b"l" + b"".join(map(bPack, xs)) + b"e"  #40 (line in Coconut source)
        if _coconut.isinstance(x, BDict):  #41 (line in Coconut source)
            entries = x.entries  #41 (line in Coconut source)
            return b"d" + b"".join(  #41 (line in Coconut source)
                (bPack(BString(key.encode("latin-1"))) + bPack(entries[key])  #42 (line in Coconut source)
                for key in sorted(entries))  #43 (line in Coconut source)
                ) + b"e"  #44 (line in Coconut source)


        raise _coconut.NotImplementedError  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'BEncode', "return": 'bytes'})  #33 (line in Coconut source)
    def bPack(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #33 (line in Coconut source)
        """
    bPack :: BEncode -> ByteString
    """  #33 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #33 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #33 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #33 (line in Coconut source)
        if not _coconut_match_check_0:  #38 (line in Coconut source)
            if _coconut_match_args_len == 1:  #38 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #38 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, BInt):  #38 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, BInt, 'BInt', 1)  #38 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #38 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_1[0]  #38 (line in Coconut source)
                        if not _coconut_match_kwargs:  #38 (line in Coconut source)
                            _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                n = _coconut_match_set_name_n  #38 (line in Coconut source)

                return b"i%de" % n  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            if _coconut_match_args_len == 1:  #39 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #39 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, BString):  #39 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, BString, 'BString', 1)  #39 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #39 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_3[0]  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                s = _coconut_match_set_name_s  #39 (line in Coconut source)

                return b"%d:%s" % (len(s), s)  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            if _coconut_match_args_len == 1:  #40 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #40 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, BList):  #40 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, BList, 'BList', 1)  #40 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #40 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_5[0]  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #40 (line in Coconut source)

                return b"l" + b"".join(map(bPack, xs)) + b"e"  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            if _coconut_match_args_len == 1:  #41 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #41 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, BDict):  #41 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, BDict, 'BDict', 1)  #41 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #41 (line in Coconut source)
                        _coconut_match_set_name_entries = _coconut_match_temp_7[0]  #41 (line in Coconut source)
                        if not _coconut_match_kwargs:  #41 (line in Coconut source)
                            _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                entries = _coconut_match_set_name_entries  #41 (line in Coconut source)

                return b"d" + b"".join(  #41 (line in Coconut source)
                    (bPack(BString(key.encode("latin-1"))) + bPack(entries[key])  #42 (line in Coconut source)
                    for key in sorted(entries))  #43 (line in Coconut source)
                    ) + b"e"  #44 (line in Coconut source)



        if _coconut_match_check_0 is False:  #33 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def bPack', _coconut_match_args, _coconut_match_kwargs)  #33 (line in Coconut source)




def bShow(x: BEncode) -> _coconut.typing.Callable[[str], str]:  #47 (line in Coconut source)
    """
    bShow :: BEncode -> ShowS
    """  #50 (line in Coconut source)
    return lambda s: bPack(x).decode("latin-1") + s  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bShow)  #47 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def bRead(s: bytes) -> Maybe[BEncode]:  #54 (line in Coconut source)
    """
    bRead :: ByteString -> Maybe BEncode
    -- the value that s starts with. A dictionary's keys have to be in order
    """  #58 (line in Coconut source)
    _coconut_case_match_to_0 = parseOnly(_value, s)  #59 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #60 (line in Coconut source)
    if TYPE_CHECKING:  #60 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #60 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #60 (line in Coconut source)
        x = _coconut.unmatched  #60 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #60 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #60 (line in Coconut source)
        if _coconut_match_temp_8 is not None:  #60 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_8[0]  #60 (line in Coconut source)
            _coconut_case_match_check_0 = True  #60 (line in Coconut source)
    if _coconut_case_match_check_0:  #60 (line in Coconut source)
        x = _coconut_match_set_name_x  #60 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #60 (line in Coconut source)
        return _coconut_tail_call_of(Just)(x)  #60 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #61 (line in Coconut source)
        if TYPE_CHECKING:  #61 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #61 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #61 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #61 (line in Coconut source)
                _coconut_case_match_check_0 = True  #61 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #61 (line in Coconut source)
            return nothing  #61 (line in Coconut source)


    # Data.BEncode's parsers:

    if _coconut_case_match_check_0 is False:  #59 (line in Coconut source)
        if TYPE_CHECKING:  #59 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #59 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #59 (line in Coconut source)
                _coconut.match_already_handled()  #59 (line in Coconut source)
            else:  #59 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #59 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #59 (line in Coconut source)

    raise _coconut_MatchError('match parseOnly(_value, s):', _coconut_case_match_to_0)  #59 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bRead)  #54 (line in Coconut source)


_string: Parser[bytes] = decimal.__bind__(lambda n: char(":").__bind__(lambda _: take(n)))  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def _entries(pairs: T.List[(_coconut.typing.Tuple[bytes, BEncode])]) -> Parser[BEncode]:  #69 (line in Coconut source)
    _coconut_where_keys_0 = [key for key, _ in pairs]  #74 (line in Coconut source)


    # (a function, since values have values in them)
    if _coconut_where_keys_0 == sorted(_coconut_where_keys_0):  #71 (line in Coconut source)
        return _coconut_tail_call_of(Parser.__pure__)(BDict({key.decode("latin-1"): x for key, x in pairs}))  #70 (line in Coconut source)
    return _coconut_tail_call_of(Parser.__fail__)("dictionary not sorted")  #72 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entries)  #69 (line in Coconut source)


_nested: Parser[BEncode] = Parser.__pure__(None).__bind__(lambda _: _value)  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)

_value: Parser[BEncode] = (  #80 (line in Coconut source)
    between(char("d"), char("e"), many_(  #81 (line in Coconut source)
        _string.__bind__(lambda key: _nested.__fmap__(lambda x: (key, x)))  #82 (line in Coconut source)
    )).__bind__(_entries)  #83 (line in Coconut source)
    .__alt__(between(char("l"), char("e"), many_(_nested)).__fmap__(BList))  #84 (line in Coconut source)
    .__alt__(_string.__fmap__(BString))  #85 (line in Coconut source)
    .__alt__(between(char("i"), char("e"), signed(decimal)).__fmap__(BInt)))  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)


__all__ = ["BEncode", "BInt", "BString", "BList", "BDict", "bRead", "bShow", "bPack"]  #90 (line in Coconut source)
