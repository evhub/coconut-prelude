#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x680ddbcd

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Web/Sqids/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Web.Sqids.Internal: how Sqids are made (Web.Sqids has the functions to call).

An ID begins with a character that says how to rearrange the alphabet, which
is why similar numbers don't have similar IDs; the numbers after it are in the
base of the alphabet's length, without its first character, which goes between
them, and the alphabet is shuffled again after each one.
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.classes import ByType  #12 (line in Coconut source)
from prelude.base.classes import Polymorphic  #12 (line in Coconut source)
from prelude.base.classes import lift  #12 (line in Coconut source)
from prelude.base.deriving import Read  #13 (line in Coconut source)
from prelude.base.deriving import deriving  #13 (line in Coconut source)
from prelude.base.instances import defines  #14 (line in Coconut source)
from prelude.base.instances import method  #14 (line in Coconut source)
from prelude.base.instances import noInstance  #14 (line in Coconut source)
from prelude.base.types import Either  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.Control.Monad.Newtype import MonadNewtype  #16 (line in Coconut source)
from prelude.Control.Monad.Reader import ReaderT  #17 (line in Coconut source)
from prelude.Control.Monad.Reader import ask  #17 (line in Coconut source)
from prelude.Control.Monad.Reader import local  #17 (line in Coconut source)
from prelude.Control.Monad.Reader import runReaderT  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import except_  #18 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #18 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #19 (line in Coconut source)
from prelude.base.classes import asTypeOf  #20 (line in Coconut source)
from prelude.base.classes import bind  #20 (line in Coconut source)
from prelude.Web.Sqids.Blocklist import defaultBlocklist  #21 (line in Coconut source)

#: sqidsVersion :: String
#: -- of the Sqids specification
sqidsVersion = "0.0.1"  #25 (line in Coconut source)


class SqidsOptions(_coconut.NamedTuple("SqidsOptions", [("alphabet", 'str'), ("minLength", 'int'), ("blocklist", '_coconut.typing.Sequence[str]')])):  #28 (line in Coconut source)
    """
    data SqidsOptions = SqidsOptions
        { alphabet :: Text  -- the characters that IDs are made of
        , minLength :: Int  -- up to 255
        , blocklist :: [Text]  -- words that they can't have in them
        }
    -- every field has a default
    """  #40 (line in Coconut source)


    #: defaultSqidsOptions :: SqidsOptions
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('alphabet', 'minLength', 'blocklist')  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        alphabet: str  #28 (line in Coconut source)
        minLength: int  #28 (line in Coconut source)
        blocklist: _coconut.typing.Sequence[str]  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (alphabet, minLength, blocklist,) = _coconut.data_field_getters(3)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    def __new__(cls,  #28 (line in Coconut source)
        alphabet: str="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789",  #29 (line in Coconut source)
        minLength: int=0,  #30 (line in Coconut source)
        blocklist: _coconut.typing.Sequence[str]=defaultBlocklist):  #31 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (alphabet, minLength, blocklist))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #28 (line in Coconut source)
        _field_defaults = {"alphabet": __new__.__defaults__[0], "minLength": __new__.__defaults__[1], "blocklist": __new__.__defaults__[2]}  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('alphabet', 'minLength', 'blocklist'))  #28 (line in Coconut source)

defaultSqidsOptions = SqidsOptions()  #44 (line in Coconut source)


@deriving(Read)  #47 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('SqidsError'))  #48 (line in Coconut source)
class _coconut_union_SqidsError(_coconut.union_base):  #48 (line in Coconut source)
    """
    data SqidsError
    """  #51 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    if TYPE_CHECKING:  #48 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SqidsNegativeNumberInInput], _coconut.typing.Type[SqidsMaxEncodingAttempts], _coconut.typing.Type[SqidsAlphabetContainsMultibyteCharacters], _coconut.typing.Type[SqidsAlphabetTooShort], _coconut.typing.Type[SqidsAlphabetRepeatedCharacters], _coconut.typing.Type[SqidsInvalidMinLength]], ...]]'  #48 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SqidsError]]'  #48 (line in Coconut source)
    else:  #48 (line in Coconut source)
        _coconut_union_variants = ('SqidsNegativeNumberInInput', 'SqidsMaxEncodingAttempts', 'SqidsAlphabetContainsMultibyteCharacters', 'SqidsAlphabetTooShort', 'SqidsAlphabetRepeatedCharacters', 'SqidsInvalidMinLength')  #48 (line in Coconut source)
class SqidsNegativeNumberInInput(_coconut_union_SqidsError, _coconut.collections.namedtuple("SqidsNegativeNumberInInput", ()), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ()  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

class SqidsMaxEncodingAttempts(_coconut_union_SqidsError, _coconut.collections.namedtuple("SqidsMaxEncodingAttempts", ()), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ()  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

class SqidsAlphabetContainsMultibyteCharacters(_coconut_union_SqidsError, _coconut.collections.namedtuple("SqidsAlphabetContainsMultibyteCharacters", ()), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ()  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

class SqidsAlphabetTooShort(_coconut_union_SqidsError, _coconut.collections.namedtuple("SqidsAlphabetTooShort", ()), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ()  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

class SqidsAlphabetRepeatedCharacters(_coconut_union_SqidsError, _coconut.collections.namedtuple("SqidsAlphabetRepeatedCharacters", ()), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ()  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

class SqidsInvalidMinLength(_coconut_union_SqidsError, _coconut.collections.namedtuple("SqidsInvalidMinLength", ()), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ()  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)



if TYPE_CHECKING:  #48 (line in Coconut source)
    SqidsError: _coconut.typing.TypeAlias = SqidsNegativeNumberInInput | SqidsMaxEncodingAttempts | SqidsAlphabetContainsMultibyteCharacters | SqidsAlphabetTooShort | SqidsAlphabetRepeatedCharacters | SqidsInvalidMinLength  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    _coconut_union_SqidsError.__union_variants__ = (SqidsNegativeNumberInInput, SqidsMaxEncodingAttempts, SqidsAlphabetContainsMultibyteCharacters, SqidsAlphabetTooShort, SqidsAlphabetRepeatedCharacters, SqidsInvalidMinLength)  #48 (line in Coconut source)
    _coconut_union_SqidsError.__union__ = _coconut_union_SqidsError  #48 (line in Coconut source)
    SqidsError = _coconut_union_SqidsError  #48 (line in Coconut source)

class SqidsContext(_coconut.NamedTuple("SqidsContext", [("sqidsAlphabet", 'str'), ("sqidsMinLength", 'int'), ("sqidsBlocklist", '_coconut.typing.Sequence[str]')])):  #60 (line in Coconut source)
    """
    data SqidsContext s
        = SqidsContext {sqidsAlphabet :: Text, sqidsMinLength :: Int, sqidsBlocklist :: [Text]}
    -- options that have been checked, with the alphabet shuffled
    """  #65 (line in Coconut source)


    #: emptySqidsContext :: SqidsContext s
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('sqidsAlphabet', 'sqidsMinLength', 'sqidsBlocklist')  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        sqidsAlphabet: str  #60 (line in Coconut source)
        sqidsMinLength: int  #60 (line in Coconut source)
        sqidsBlocklist: _coconut.typing.Sequence[str]  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sqidsAlphabet, sqidsMinLength, sqidsBlocklist,) = _coconut.data_field_getters(3)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sqidsAlphabet', 'sqidsMinLength', 'sqidsBlocklist'))  #60 (line in Coconut source)

emptySqidsContext = SqidsContext("", 0, ())  #69 (line in Coconut source)


if TYPE_CHECKING:  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def _context(options: SqidsOptions) -> Either[SqidsError, SqidsContext]:  #72 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #72 (line in Coconut source)
            if _coconut.isinstance(options, SqidsOptions):  #72 (line in Coconut source)
                pass  #72 (line in Coconut source)
            else:  #72 (line in Coconut source)
                _coconut.match_must_be_total(options)  #72 (line in Coconut source)
        if _coconut.isinstance(options, SqidsOptions):  #74 (line in Coconut source)
            _coconut_case_chars_0 = options.alphabet  #74 (line in Coconut source)
            if not _coconut_case_chars_0.isascii():  #74 (line in Coconut source)
                return Left(SqidsAlphabetContainsMultibyteCharacters())  #75 (line in Coconut source)
        if _coconut.isinstance(options, SqidsOptions):  #76 (line in Coconut source)
            _coconut_case_chars_1 = options.alphabet  #76 (line in Coconut source)
            if len(_coconut_case_chars_1) < 3:  #76 (line in Coconut source)
                return Left(SqidsAlphabetTooShort())  #76 (line in Coconut source)
        if _coconut.isinstance(options, SqidsOptions):  #77 (line in Coconut source)
            _coconut_case_chars_2 = options.alphabet  #77 (line in Coconut source)
            if len(set(_coconut_case_chars_2)) != len(_coconut_case_chars_2):  #77 (line in Coconut source)
                return Left(SqidsAlphabetRepeatedCharacters())  #78 (line in Coconut source)
        if _coconut.isinstance(options, SqidsOptions):  #79 (line in Coconut source)
            _coconut_case_shortest_0 = options.minLength  #79 (line in Coconut source)
            if not 0 <= _coconut_case_shortest_0 <= 255:  #79 (line in Coconut source)
                return Left(SqidsInvalidMinLength())  #80 (line in Coconut source)
        if _coconut.isinstance(options, SqidsOptions):  #81 (line in Coconut source)
            _coconut_case_chars_3 = _coconut_sentinel  #81 (line in Coconut source)
            _coconut_case_shortest_1 = options.minLength  #81 (line in Coconut source)
            words = options.blocklist  #81 (line in Coconut source)
            return Right(  #81 (line in Coconut source)
                SqidsContext(shuffle(_coconut_case_chars_3), _coconut_case_shortest_1, filteredBlocklist(_coconut_case_chars_3, words)))  #82 (line in Coconut source)


        # The monad:


        raise _coconut.NotImplementedError  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    @_coconut_match_params('1 options', {"options": 'SqidsOptions', "return": 'Either[SqidsError, SqidsContext]'})  #72 (line in Coconut source)
    def _context(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #72 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
        if not _coconut_match_check_0:  #74 (line in Coconut source)
            if not TYPE_CHECKING:  #74 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], SqidsOptions)) if _coconut_match_args_len == 1 else False  #74 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #74 (line in Coconut source)
                if _coconut_match_args_len == 1:  #74 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #74 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_0, SqidsOptions)):  #74 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is SqidsOptions and _coconut.len(_coconut_match_temp_0) == 3 else _coconut_match_data_fields(_coconut_match_temp_0, SqidsOptions, 'SqidsOptions', 3)  #74 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #74 (line in Coconut source)
                            _coconut_match_set_name_chars = _coconut_match_temp_1[0]  #74 (line in Coconut source)
                            if not _coconut_match_kwargs:  #74 (line in Coconut source)
                                _coconut_match_check_0 = True  #74 (line in Coconut source)
                if _coconut_match_check_0:  #74 (line in Coconut source)
                    chars = _coconut_match_set_name_chars  #74 (line in Coconut source)
                    if not chars.isascii():  #74 (line in Coconut source)

                        return _coconut_tail_call_of(Left)(SqidsAlphabetContainsMultibyteCharacters())  #75 (line in Coconut source)
                    else:  #74 (line in Coconut source)
                        _coconut_match_check_0 = False  #74 (line in Coconut source)
                        if not TYPE_CHECKING:  #74 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], SqidsOptions)) if _coconut_match_args_len == 1 else False  #74 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #76 (line in Coconut source)
                if _coconut_match_args_len == 1:  #76 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #76 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_2, SqidsOptions)):  #76 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is SqidsOptions and _coconut.len(_coconut_match_temp_2) == 3 else _coconut_match_data_fields(_coconut_match_temp_2, SqidsOptions, 'SqidsOptions', 3)  #76 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #76 (line in Coconut source)
                            _coconut_match_set_name_chars = _coconut_match_temp_3[0]  #76 (line in Coconut source)
                            if not _coconut_match_kwargs:  #76 (line in Coconut source)
                                _coconut_match_check_0 = True  #76 (line in Coconut source)
                if _coconut_match_check_0:  #76 (line in Coconut source)
                    chars = _coconut_match_set_name_chars  #76 (line in Coconut source)
                    if len(chars) < 3:  #76 (line in Coconut source)

                        return _coconut_tail_call_of(Left)(SqidsAlphabetTooShort())  #76 (line in Coconut source)
                    else:  #76 (line in Coconut source)
                        _coconut_match_check_0 = False  #76 (line in Coconut source)
                        if not TYPE_CHECKING:  #76 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], SqidsOptions)) if _coconut_match_args_len == 1 else False  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #77 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #77 (line in Coconut source)
                if _coconut_match_args_len == 1:  #77 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #77 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, SqidsOptions)):  #77 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is SqidsOptions and _coconut.len(_coconut_match_temp_4) == 3 else _coconut_match_data_fields(_coconut_match_temp_4, SqidsOptions, 'SqidsOptions', 3)  #77 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #77 (line in Coconut source)
                            _coconut_match_set_name_chars = _coconut_match_temp_5[0]  #77 (line in Coconut source)
                            if not _coconut_match_kwargs:  #77 (line in Coconut source)
                                _coconut_match_check_0 = True  #77 (line in Coconut source)
                if _coconut_match_check_0:  #77 (line in Coconut source)
                    chars = _coconut_match_set_name_chars  #77 (line in Coconut source)
                    if len(set(chars)) != len(chars):  #77 (line in Coconut source)

                        return _coconut_tail_call_of(Left)(SqidsAlphabetRepeatedCharacters())  #78 (line in Coconut source)
                    else:  #77 (line in Coconut source)
                        _coconut_match_check_0 = False  #77 (line in Coconut source)
                        if not TYPE_CHECKING:  #77 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], SqidsOptions)) if _coconut_match_args_len == 1 else False  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #79 (line in Coconut source)
                if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #79 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, SqidsOptions)):  #79 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is SqidsOptions and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, SqidsOptions, 'SqidsOptions', 3)  #79 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #79 (line in Coconut source)
                            _coconut_match_set_name_shortest = _coconut_match_temp_7[1]  #79 (line in Coconut source)
                            if not _coconut_match_kwargs:  #79 (line in Coconut source)
                                _coconut_match_check_0 = True  #79 (line in Coconut source)
                if _coconut_match_check_0:  #79 (line in Coconut source)
                    shortest = _coconut_match_set_name_shortest  #79 (line in Coconut source)
                    if not 0 <= shortest <= 255:  #79 (line in Coconut source)

                        return _coconut_tail_call_of(Left)(SqidsInvalidMinLength())  #80 (line in Coconut source)
                    else:  #79 (line in Coconut source)
                        _coconut_match_check_0 = False  #79 (line in Coconut source)
                        if not TYPE_CHECKING:  #79 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], SqidsOptions)) if _coconut_match_args_len == 1 else False  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #81 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #81 (line in Coconut source)
                if _coconut_match_args_len == 1:  #81 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #81 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, SqidsOptions)):  #81 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is SqidsOptions and _coconut.len(_coconut_match_temp_8) == 3 else _coconut_match_data_fields(_coconut_match_temp_8, SqidsOptions, 'SqidsOptions', 3)  #81 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #81 (line in Coconut source)
                            _coconut_match_set_name_chars = _coconut_match_temp_9[0]  #81 (line in Coconut source)
                            _coconut_match_set_name_shortest = _coconut_match_temp_9[1]  #81 (line in Coconut source)
                            _coconut_match_set_name_words = _coconut_match_temp_9[2]  #81 (line in Coconut source)
                            if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                _coconut_match_check_0 = True  #81 (line in Coconut source)
                if _coconut_match_check_0:  #81 (line in Coconut source)
                    chars = _coconut_match_set_name_chars  #81 (line in Coconut source)
                    shortest = _coconut_match_set_name_shortest  #81 (line in Coconut source)
                    words = _coconut_match_set_name_words  #81 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(  #81 (line in Coconut source)
                        SqidsContext(shuffle(chars), shortest, filteredBlocklist(chars, words)))  #82 (line in Coconut source)






        if _coconut_match_check_0 is False:  #72 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _context', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)




_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #89 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #89 (line in Coconut source)
if TYPE_CHECKING:  #89 (line in Coconut source)
    class _coconut_data_fields_SqidsT(_coconut.typing.Tuple['ReaderT[SqidsContext, T.Any, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #89 (line in Coconut source)
        __match_args__ = ('unwrapSqidsT',)  #89 (line in Coconut source)
        def __new__(cls, unwrapSqidsT: 'ReaderT[SqidsContext, T.Any, _coconut_typevar_A_0]') -> 'SqidsT[_coconut.typing.Any, _coconut_typevar_A_0]':  #89 (line in Coconut source)
            raise _coconut.NotImplementedError()  #89 (line in Coconut source)
        @_coconut.property  #89 (line in Coconut source)
        def unwrapSqidsT(self) -> 'ReaderT[SqidsContext, T.Any, _coconut_typevar_A_0]':  #89 (line in Coconut source)
            raise _coconut.NotImplementedError()  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    class _coconut_data_fields_SqidsT(_coconut.NamedTuple("SqidsT", [("unwrapSqidsT", 'ReaderT[SqidsContext, T.Any, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #89 (line in Coconut source)
        __slots__ = ()  #89 (line in Coconut source)
class SqidsT(_coconut_data_fields_SqidsT[_coconut_typevar_M_0, _coconut_typevar_A_0], MonadNewtype[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #89 (line in Coconut source)
    """
    newtype SqidsT s m a
    -- a monad transformer that has checked options, and SqidsErrors
    """  #93 (line in Coconut source)

    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ('unwrapSqidsT',)  #89 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #89 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #89 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        unwrapSqidsT: ReaderT[SqidsContext, T.Any, _coconut_typevar_A_0]  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unwrapSqidsT,) = _coconut.data_field_getters(1)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #89 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #89 (line in Coconut source)
        __iter_getitem__ = None  #89 (line in Coconut source)

    @classmethod  #95 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    def __lift__(cls, m: T.Any) -> T.Self:  #96 (line in Coconut source)
        return _coconut_tail_call_of(cls.over)(  #96 (line in Coconut source)
            # (what's inside is a ReaderT over an ExceptT)
            m if (isinstance)(m, Polymorphic) else lift(lift(m)))  #98 (line in Coconut source)


    @classmethod  #101 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    def __sqids__(cls, func: _coconut.typing.Callable[[SqidsContext], Either[SqidsError, T.Any]]) -> T.Self:  #102 (line in Coconut source)
        return _coconut_tail_call_of(cls.over)((bind)(ask, (lambda context: lift(except_(func(context))))))  #103 (line in Coconut source)


    #: type Sqids s = SqidsT s Identity

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unwrapSqidsT',))  #103 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #107 (line in Coconut source)
if TYPE_CHECKING:  #107 (line in Coconut source)
    Sqids = _coconut.TypeAliasType("Sqids", 'SqidsT[Identity, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #107 (line in Coconut source)
else:  #107 (line in Coconut source)
    Sqids = _coconut_type_alias('Sqids', 'SqidsT[Identity, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #107 (line in Coconut source)



@_coconut_tco  #110 (line in Coconut source)
def _with_context(name: str, func: _coconut.typing.Callable[[SqidsContext], Either[SqidsError, T.Any]]) -> T.Any:  #110 (line in Coconut source)
    """An action of any MonadSqids: a SqidsT, or a transformer over one."""  #111 (line in Coconut source)
    return _coconut_tail_call_of(ByType)(name, lambda example: _sqids_at(name, func, example))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_context)  #110 (line in Coconut source)


if TYPE_CHECKING:  #115 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    def _sqids_at(name: str, func: _coconut.typing.Callable[[SqidsContext], Either[SqidsError, T.Any]], example: T.Any) -> T.Any:  #115 (line in Coconut source)

        _coconut_case_example_0 = example  #121 (line in Coconut source)
        if (defines)(_coconut_case_example_0, "__sqids__"):  #121 (line in Coconut source)
            return method(_coconut_case_example_0, "__sqids__")(func)  #122 (line in Coconut source)
        _coconut_case_example_1 = _coconut_sentinel  #123 (line in Coconut source)
        if (defines)(_coconut_case_example_1, "__lift__"):  #123 (line in Coconut source)
            return method(_coconut_case_example_1, "__lift__")(_with_context(name, func))  #124 (line in Coconut source)
        _coconut_case_example_2 = _coconut_sentinel  #125 (line in Coconut source)
        return noInstance("MonadSqids", _coconut_case_example_2)  #125 (line in Coconut source)


else:  #115 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    @_coconut_match_params('0 name, func, example', {"name": 'str', "func": '_coconut.typing.Callable[[SqidsContext], Either[SqidsError, T.Any]]', "example": 'T.Any', "return": 'T.Any'})  #115 (line in Coconut source)
    def _sqids_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #115 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #115 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #115 (line in Coconut source)
        if not _coconut_match_check_1:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #121 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #121 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_10  #121 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_11  #121 (line in Coconut source)
                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                    _coconut_match_check_1 = True  #121 (line in Coconut source)
            if _coconut_match_check_1:  #121 (line in Coconut source)
                func = _coconut_match_set_name_func  #121 (line in Coconut source)
                example = _coconut_match_set_name_example  #121 (line in Coconut source)
                if (defines)(example, "__sqids__"):  #121 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__sqids__"))(func)  #122 (line in Coconut source)
                else:  #121 (line in Coconut source)
                    _coconut_match_check_1 = False  #121 (line in Coconut source)

        if not _coconut_match_check_1:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #123 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #123 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #123 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_12  #123 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_13  #123 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_14  #123 (line in Coconut source)
                if not _coconut_match_kwargs:  #123 (line in Coconut source)
                    _coconut_match_check_1 = True  #123 (line in Coconut source)
            if _coconut_match_check_1:  #123 (line in Coconut source)
                name = _coconut_match_set_name_name  #123 (line in Coconut source)
                func = _coconut_match_set_name_func  #123 (line in Coconut source)
                example = _coconut_match_set_name_example  #123 (line in Coconut source)
                if (defines)(example, "__lift__"):  #123 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(_with_context(name, func))  #124 (line in Coconut source)
                else:  #123 (line in Coconut source)
                    _coconut_match_check_1 = False  #123 (line in Coconut source)

        if not _coconut_match_check_1:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("example" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("example")  #125 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_15  #125 (line in Coconut source)
                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                    _coconut_match_check_1 = True  #125 (line in Coconut source)
            if _coconut_match_check_1:  #125 (line in Coconut source)
                example = _coconut_match_set_name_example  #125 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadSqids", example)  #125 (line in Coconut source)



        if _coconut_match_check_1 is False:  #115 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sqids_at', _coconut_match_args, _coconut_match_kwargs)  #115 (line in Coconut source)




@_coconut_tco  #128 (line in Coconut source)
def sqidsEncode(numbers: _coconut.typing.Iterable[int]) -> T.Any:  #128 (line in Coconut source)
    """
    sqidsEncode :: MonadSqids s m => [s] -> m Text
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(_with_context)("sqidsEncode", _coconut_complex_partial(_encoded, {1: tuple(numbers)}, 2, ()))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sqidsEncode)  #128 (line in Coconut source)


if TYPE_CHECKING:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def _encoded(context: SqidsContext, numbers: _coconut.typing.Sequence[int]) -> Either[SqidsError, str]:  #135 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((numbers,)))  #137 (line in Coconut source)
        if _coconut.isinstance(numbers, _coconut.abc.Sequence) and not _coconut.isinstance(numbers, (_coconut.str, _coconut.bytes)) and _coconut.len(numbers) == 0:  #137 (line in Coconut source)
            return Right("")  #137 (line in Coconut source)
        if min(numbers) < 0:  #138 (line in Coconut source)
            return Left(SqidsNegativeNumberInInput())  #138 (line in Coconut source)
        return encodeNumbers(context, numbers, 0)  #139 (line in Coconut source)


else:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    @_coconut_match_params('0 context, numbers', {"context": 'SqidsContext', "numbers": '_coconut.typing.Sequence[int]', "return": 'Either[SqidsError, str]'})  #135 (line in Coconut source)
    def _encoded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #135 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #135 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #135 (line in Coconut source)
        if not _coconut_match_check_2:  #137 (line in Coconut source)
            if _coconut_match_args_len == 2:  #137 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #137 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 0):  #137 (line in Coconut source)
                    if not _coconut_match_kwargs:  #137 (line in Coconut source)
                        _coconut_match_check_2 = True  #137 (line in Coconut source)
            if _coconut_match_check_2:  #137 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #137 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #137 (line in Coconut source)

                return _coconut_tail_call_of(Right)("")  #137 (line in Coconut source)

        if not _coconut_match_check_2:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #138 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("numbers" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("numbers")  #138 (line in Coconut source)
                _coconut_match_set_name_numbers = _coconut_match_temp_17  #138 (line in Coconut source)
                if not _coconut_match_kwargs:  #138 (line in Coconut source)
                    _coconut_match_check_2 = True  #138 (line in Coconut source)
            if _coconut_match_check_2:  #138 (line in Coconut source)
                numbers = _coconut_match_set_name_numbers  #138 (line in Coconut source)
                if min(numbers) < 0:  #138 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(SqidsNegativeNumberInInput())  #138 (line in Coconut source)
                else:  #138 (line in Coconut source)
                    _coconut_match_check_2 = False  #138 (line in Coconut source)

        if not _coconut_match_check_2:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #139 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("context" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("numbers" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("context")  #139 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("numbers")  #139 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_temp_18  #139 (line in Coconut source)
                _coconut_match_set_name_numbers = _coconut_match_temp_19  #139 (line in Coconut source)
                if not _coconut_match_kwargs:  #139 (line in Coconut source)
                    _coconut_match_check_2 = True  #139 (line in Coconut source)
            if _coconut_match_check_2:  #139 (line in Coconut source)
                context = _coconut_match_set_name_context  #139 (line in Coconut source)
                numbers = _coconut_match_set_name_numbers  #139 (line in Coconut source)

                return _coconut_tail_call_of(encodeNumbers)(context, numbers, 0)  #139 (line in Coconut source)



        if _coconut_match_check_2 is False:  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _encoded', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)




@_coconut_tco  #142 (line in Coconut source)
def sqidsDecode(sqid: str) -> T.Any:  #142 (line in Coconut source)
    """
    sqidsDecode :: MonadSqids s m => Text -> m [s]
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(_with_context)(  #146 (line in Coconut source)
        "sqidsDecode", lambda context: Right(decodeWithAlphabet(context.sqidsAlphabet, sqid)))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sqidsDecode)  #142 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def sqidsContext(options: SqidsOptions) -> T.Any:  #151 (line in Coconut source)
    """
    sqidsContext :: (MonadSqids s m, MonadError SqidsError m) => SqidsOptions -> m (SqidsContext s)
    -- for local, or just to check some options
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(_with_context)("sqidsContext", lambda _: _context(options))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sqidsContext)  #151 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def runSqidsT(options: SqidsOptions, m: T.Any) -> T.Any:  #159 (line in Coconut source)
    """
    runSqidsT :: Monad m => SqidsOptions -> SqidsT s m a -> m (Either SqidsError a)
    """  #162 (line in Coconut source)
    _coconut_where_checked_0 = (bind)(SqidsT.resolve(sqidsContext(options)), (lambda context: (  #164 (line in Coconut source)
        local(const(context), SqidsT.resolve(m)))))  #165 (line in Coconut source)


    return _coconut_tail_call_of(runExceptT)(runReaderT(_coconut_where_checked_0.unwrapSqidsT, emptySqidsContext))  #163 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSqidsT)  #159 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def sqidsT(m: T.Any) -> T.Any:  #169 (line in Coconut source)
    """
    sqidsT :: Monad m => SqidsT s m a -> m (Either SqidsError a)
    -- with the default options
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(runSqidsT)(defaultSqidsOptions, m)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sqidsT)  #169 (line in Coconut source)


def runSqids(options: SqidsOptions, m: T.Any) -> Either[SqidsError, T.Any]:  #177 (line in Coconut source)
    """
    runSqids :: SqidsOptions -> Sqids s a -> Either SqidsError a
    """  #180 (line in Coconut source)
    return ((asTypeOf)(runSqidsT(options, m), Identity(None))).runIdentity  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSqids)  #177 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def sqids(m: T.Any) -> Either[SqidsError, T.Any]:  #184 (line in Coconut source)
    """
    sqids :: Sqids s a -> Either SqidsError a
    -- with the default options
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(runSqids)(defaultSqidsOptions, m)  #189 (line in Coconut source)


# The algorithm:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sqids)  #184 (line in Coconut source)


def shuffle(alphabet_: str) -> str:  #195 (line in Coconut source)
    """
    shuffle :: Text -> Text
    -- always in the same way
    """  #199 (line in Coconut source)
    _coconut_where_size_0 = len(alphabet_)  #201 (line in Coconut source)

    @_coconut_tco  #203 (line in Coconut source)
    def _coconut_where_swapped_0(chars: str, i: int) -> str:  #203 (line in Coconut source)
        r = (i * (_coconut_where_size_0 - i - 1) + ord(chars[i]) + ord(chars[_coconut_where_size_0 - i - 1])) % _coconut_where_size_0  #204 (line in Coconut source)
        return _coconut_tail_call_of(swapChars)(i, r, chars)  #205 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_swapped_0, None, lambda: {"str": lambda: str, "int": lambda: int})  #203 (line in Coconut source)


    return reduce(_coconut_where_swapped_0, range(_coconut_where_size_0 - 1), alphabet_)  #200 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shuffle)  #195 (line in Coconut source)


def swapChars(m: int, n: int, chars: str) -> str:  #208 (line in Coconut source)
    """swapChars :: Int -> Int -> Text -> Text"""  #209 (line in Coconut source)
    _coconut_where_first_0, _coconut_where_last_0 = sorted([m, n])  #221 (line in Coconut source)


    return ((  #210 (line in Coconut source)
            chars[:_coconut_where_first_0]  #212 (line in Coconut source)
            + chars[_coconut_where_last_0]  #213 (line in Coconut source)
            + chars[_coconut_where_first_0 + 1:_coconut_where_last_0]  #214 (line in Coconut source)
            + chars[_coconut_where_first_0]  #215 (line in Coconut source)
            + chars[_coconut_where_last_0 + 1:])  #216 (line in Coconut source)
        if m != n  #218 (line in Coconut source)
        else chars)  #219 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(swapChars)  #208 (line in Coconut source)


def rearrangeAlphabet(increment: int, alphabet_: str, numbers: _coconut.typing.Sequence[int]) -> str:  #224 (line in Coconut source)
    """
    rearrangeAlphabet :: Int -> Text -> [a] -> Text
    -- beginning at a character that depends on all of the numbers, and on how
    --  many times they've made an ID with a blocked word in it
    """  #229 (line in Coconut source)
    _coconut_where_size_1 = len(alphabet_)  #231 (line in Coconut source)
    _coconut_where_offset_0 = (  #232 (line in Coconut source)
        increment  #233 (line in Coconut source)
        + len(numbers)  #234 (line in Coconut source)
        + sum((i + ord(alphabet_[n % _coconut_where_size_1]) for i, n in enumerate(numbers)))) % _coconut_where_size_1  #235 (line in Coconut source)


    return alphabet_[_coconut_where_offset_0:] + alphabet_[:_coconut_where_offset_0]  #230 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rearrangeAlphabet)  #224 (line in Coconut source)


def toId(n: int, alphabet_: str) -> str:  #239 (line in Coconut source)
    """toId :: a -> Text -> Text -- a number, with the characters of an alphabet as its digits"""  #240 (line in Coconut source)
    _coconut_where_rest_0, _coconut_where_digit_0 = divmod(n, len(alphabet_))  #242 (line in Coconut source)


    return toId(_coconut_where_rest_0, alphabet_) + alphabet_[_coconut_where_digit_0] if _coconut_where_rest_0 else alphabet_[_coconut_where_digit_0]  #241 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toId)  #239 (line in Coconut source)


def toNumber(chars: str, alphabet_: str) -> int:  #245 (line in Coconut source)
    """toNumber :: Text -> Text -> a -- the opposite of toId"""  #246 (line in Coconut source)
    return reduce(lambda n, c: n * len(alphabet_) + alphabet_.index(c), chars, 0)  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toNumber)  #245 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def encodeNumbers(  #250 (line in Coconut source)
    context: SqidsContext,  #251 (line in Coconut source)
    numbers: _coconut.typing.Sequence[int],  #252 (line in Coconut source)
    increment: int  #253 (line in Coconut source)
    ) -> Either[SqidsError, str]:  #254 (line in Coconut source)
    """
    An ID for some numbers, after a number of tries that had blocked words.
    """  #257 (line in Coconut source)
    while True:  #250 (line in Coconut source)
        if increment > len(context.sqidsAlphabet):  #258 (line in Coconut source)
            return _coconut_tail_call_of(Left)(SqidsMaxEncodingAttempts())  #259 (line in Coconut source)
        alphabet_ = rearrangeAlphabet(increment, context.sqidsAlphabet, numbers)  #260 (line in Coconut source)
        alphabets = (tuple)(_coconut_iter_getitem(iterate(shuffle, alphabet_[::-1]), _coconut.slice(None, len(numbers))))  #261 (line in Coconut source)
        # (each number is followed by the first character of the alphabet it was made with)
        ends = [chars[0] for chars in alphabets[:-1]] + ["",]  #263 (line in Coconut source)
        sqid = alphabet_[0] + "".join(  #264 (line in Coconut source)
            [toId(n, chars[1:]) + end for n, chars, end in zip(numbers, alphabets, ends)])  #265 (line in Coconut source)
        padded = _padded(context.sqidsMinLength, alphabets[-1], sqid)  #267 (line in Coconut source)
        if isBlockedId(context.sqidsBlocklist, padded):  #268 (line in Coconut source)
            try:  #269 (line in Coconut source)
                _coconut_tre_check_0 = encodeNumbers is _coconut_recursive_func_0  #269 (line in Coconut source)
            except _coconut.NameError:  #269 (line in Coconut source)
                _coconut_tre_check_0 = False  #269 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #269 (line in Coconut source)
                (context, numbers, increment,) = (context, numbers, increment + 1,)  #269 (line in Coconut source)
                continue  #269 (line in Coconut source)
            else:  #269 (line in Coconut source)
                return _coconut_tail_call_of(encodeNumbers)(context, numbers, increment + 1)  #269 (line in Coconut source)

        return _coconut_tail_call_of(Right)(padded)  #270 (line in Coconut source)
        return None  #250 (line in Coconut source)


_coconut_recursive_func_0 = encodeNumbers  #250 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeNumbers)  #250 (line in Coconut source)


def _padded(shortest: int, chars: str, sqid: str) -> str:  #273 (line in Coconut source)
    """An ID that's long enough, with what it's followed by after a separator, so that it's not read."""  #274 (line in Coconut source)
    _coconut_where_more_0 = _coconut_iter_getitem(iterate(shuffle, shuffle(chars)), _coconut.slice(None, shortest // len(chars) + 1))  #280 (line in Coconut source)


    return (  #275 (line in Coconut source)
        sqid  #276 (line in Coconut source)
        if len(sqid) >= shortest  #277 (line in Coconut source)
        else (sqid + chars[0] + "".join(_coconut_where_more_0))[:shortest])  #278 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_padded)  #273 (line in Coconut source)


def decodeWithAlphabet(alphabet_: str, sqid: str) -> _coconut.typing.Sequence[int]:  #283 (line in Coconut source)
    """
    decodeWithAlphabet :: Text -> Text -> [a]
    -- no numbers, if it isn't an ID
    """  #287 (line in Coconut source)
    _coconut_where_offset_1 = alphabet_.find(sqid[:1])  #297 (line in Coconut source)


    return (  #288 (line in Coconut source)
        list(  #289 (line in Coconut source)
            unfold(  #290 (line in Coconut source)
                decodeStep, (sqid[1:], (alphabet_[_coconut_where_offset_1:] + alphabet_[:_coconut_where_offset_1])[::-1])))  #291 (line in Coconut source)
        if sqid and all((c in alphabet_ for c in sqid)) else [])  #294 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeWithAlphabet)  #283 (line in Coconut source)


def decodeStep(state: (_coconut.typing.Tuple[str, str])) -> _coconut.typing.Optional[(_coconut.typing.Tuple[int, (_coconut.typing.Tuple[str, str])])]:  #300 (line in Coconut source)
    """The next number, if there is one, and what's after it."""  #301 (line in Coconut source)
    sqid, alphabet_ = state  #302 (line in Coconut source)
    chunk, _, rest = sqid.partition(alphabet_[0])  #303 (line in Coconut source)
    if not chunk:  #304 (line in Coconut source)
        return None  #305 (line in Coconut source)
    return (toNumber(chunk, alphabet_[1:]), (rest, shuffle(alphabet_)))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeStep)  #300 (line in Coconut source)


def filteredBlocklist(alphabet_: str, words: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[str]:  #309 (line in Coconut source)
    """
    filteredBlocklist :: Text -> [Text] -> [Text]
    -- the words that an ID could have in it, in lowercase
    """  #313 (line in Coconut source)
    _coconut_where_possible_0 = alphabet_.lower()  #319 (line in Coconut source)


    return [  #314 (line in Coconut source)
        word  #315 (line in Coconut source)
        for word in map(((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower")), words)  #316 (line in Coconut source)
        if len(word) >= 3 and all((c in _coconut_where_possible_0 for c in word))]  #317 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(filteredBlocklist)  #309 (line in Coconut source)


def isBlockedId(words: _coconut.typing.Sequence[str], sqid: str) -> bool:  #322 (line in Coconut source)
    """
    isBlockedId :: [Text] -> Text -> Bool
    -- whether it has a word in it, or only at its start or end if the word has
    --  digits (as those are mostly ones that just look like letters)
    """  #327 (line in Coconut source)
    return any((_has_word(sqid.lower(), word) for word in words if len(word) <= len(sqid)))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isBlockedId)  #322 (line in Coconut source)


if TYPE_CHECKING:  #331 (line in Coconut source)
    @_coconut_tco  #331 (line in Coconut source)
    def _has_word(sqid: str, word: str) -> bool:  #331 (line in Coconut source)

        if len(sqid) <= 3 or len(word) <= 3:  #333 (line in Coconut source)
            return word == sqid  #333 (line in Coconut source)
        if any((c in "0123456789" for c in word)):  #334 (line in Coconut source)
            return sqid.startswith(word) or sqid.endswith(word)  #335 (line in Coconut source)
        return word in sqid  #336 (line in Coconut source)


else:  #331 (line in Coconut source)
    @_coconut_tco  #331 (line in Coconut source)
    @_coconut_match_params('0 sqid, word', {"sqid": 'str', "word": 'str', "return": 'bool'})  #331 (line in Coconut source)
    def _has_word(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #331 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #331 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #331 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #331 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #331 (line in Coconut source)
        if not _coconut_match_check_3:  #333 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #333 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("sqid" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("word" in _coconut_match_kwargs)):  #333 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("sqid")  #333 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("word")  #333 (line in Coconut source)
                _coconut_match_set_name_sqid = _coconut_match_temp_20  #333 (line in Coconut source)
                _coconut_match_set_name_word = _coconut_match_temp_21  #333 (line in Coconut source)
                if not _coconut_match_kwargs:  #333 (line in Coconut source)
                    _coconut_match_check_3 = True  #333 (line in Coconut source)
            if _coconut_match_check_3:  #333 (line in Coconut source)
                sqid = _coconut_match_set_name_sqid  #333 (line in Coconut source)
                word = _coconut_match_set_name_word  #333 (line in Coconut source)
                if len(sqid) <= 3 or len(word) <= 3:  #333 (line in Coconut source)

                    return word == sqid  #333 (line in Coconut source)
                else:  #333 (line in Coconut source)
                    _coconut_match_check_3 = False  #333 (line in Coconut source)

        if not _coconut_match_check_3:  #334 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #334 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("sqid" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("word" in _coconut_match_kwargs)):  #334 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("sqid")  #334 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("word")  #334 (line in Coconut source)
                _coconut_match_set_name_sqid = _coconut_match_temp_22  #334 (line in Coconut source)
                _coconut_match_set_name_word = _coconut_match_temp_23  #334 (line in Coconut source)
                if not _coconut_match_kwargs:  #334 (line in Coconut source)
                    _coconut_match_check_3 = True  #334 (line in Coconut source)
            if _coconut_match_check_3:  #334 (line in Coconut source)
                sqid = _coconut_match_set_name_sqid  #334 (line in Coconut source)
                word = _coconut_match_set_name_word  #334 (line in Coconut source)
                if any((c in "0123456789" for c in word)):  #334 (line in Coconut source)

                    if TYPE_CHECKING:  #335 (line in Coconut source)
                        return sqid.startswith(word) or sqid.endswith(word)  #335 (line in Coconut source)
                    else:  #335 (line in Coconut source)
                        _coconut_tail_operand_0 = sqid.startswith(word)  #335 (line in Coconut source)
                        if _coconut_tail_operand_0:  #335 (line in Coconut source)
                            return _coconut_tail_operand_0  #335 (line in Coconut source)
                        return _coconut_tail_call_of(sqid.endswith)(word)  #335 (line in Coconut source)

                else:  #334 (line in Coconut source)
                    _coconut_match_check_3 = False  #334 (line in Coconut source)

        if not _coconut_match_check_3:  #336 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #336 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("sqid" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("word" in _coconut_match_kwargs)):  #336 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("sqid")  #336 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("word")  #336 (line in Coconut source)
                _coconut_match_set_name_sqid = _coconut_match_temp_24  #336 (line in Coconut source)
                _coconut_match_set_name_word = _coconut_match_temp_25  #336 (line in Coconut source)
                if not _coconut_match_kwargs:  #336 (line in Coconut source)
                    _coconut_match_check_3 = True  #336 (line in Coconut source)
            if _coconut_match_check_3:  #336 (line in Coconut source)
                sqid = _coconut_match_set_name_sqid  #336 (line in Coconut source)
                word = _coconut_match_set_name_word  #336 (line in Coconut source)

                return word in sqid  #336 (line in Coconut source)



        if _coconut_match_check_3 is False:  #331 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _has_word', _coconut_match_args, _coconut_match_kwargs)  #331 (line in Coconut source)




__all__ = [  #339 (line in Coconut source)
    "sqidsVersion", "SqidsOptions", "SqidsError", "SqidsNegativeNumberInInput",  #340 (line in Coconut source)
    "SqidsMaxEncodingAttempts",  #341 (line in Coconut source)
    "SqidsAlphabetContainsMultibyteCharacters",  #342 (line in Coconut source)
    "SqidsAlphabetTooShort",  #343 (line in Coconut source)
    "SqidsAlphabetRepeatedCharacters", "SqidsInvalidMinLength",  #344 (line in Coconut source)
    "SqidsContext",  #345 (line in Coconut source)
    "emptySqidsContext",  #346 (line in Coconut source)
    "defaultSqidsOptions",  #347 (line in Coconut source)
    "sqidsEncode",  #348 (line in Coconut source)
    "sqidsDecode",  #349 (line in Coconut source)
    "sqidsContext", "SqidsT", "Sqids", "runSqidsT", "sqidsT", "runSqids", "sqids",  #350 (line in Coconut source)
    "filteredBlocklist",  #351 (line in Coconut source)
    "rearrangeAlphabet",  #352 (line in Coconut source)
    "encodeNumbers",  #353 (line in Coconut source)
    "decodeWithAlphabet",  #354 (line in Coconut source)
    "decodeStep",  #355 (line in Coconut source)
    "shuffle", "swapChars", "toId", "toNumber", "isBlockedId"]  #356 (line in Coconut source)
