#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2a2e8f80

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Test/Tasty/Golden/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Test.Tasty.Golden.Internal (from the tasty-golden package): tests that compare with a file, and their options."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

from prelude.base.classes import fmap  #5 (line in Coconut source)
from prelude.base.classes import bind  #5 (line in Coconut source)
from prelude.base.classes import pure  #5 (line in Coconut source)
from prelude.base.deriving import deriving  #6 (line in Coconut source)
from prelude.base.deriving import Ord  #6 (line in Coconut source)
from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Nothing  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.Control.Exception import displayException  #10 (line in Coconut source)
from prelude.Control.Exception import throwIO  #10 (line in Coconut source)
from prelude.Control.Exception import try_  #10 (line in Coconut source)
from prelude.Control.Monad import when  #11 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #12 (line in Coconut source)
from prelude.Options.Applicative import Parser  #13 (line in Coconut source)
from prelude.Options.Applicative import idm  #13 (line in Coconut source)
from prelude.Options.Applicative import metavar  #13 (line in Coconut source)
from prelude.Test.Tasty.Options import IsOption  #14 (line in Coconut source)
from prelude.Test.Tasty.Options import Option  #14 (line in Coconut source)
from prelude.Test.Tasty.Options import OptionSet  #14 (line in Coconut source)
from prelude.Test.Tasty.Options import lookupOption  #14 (line in Coconut source)
from prelude.Test.Tasty.Options import mkFlagCLParser  #14 (line in Coconut source)
from prelude.Test.Tasty.Options import mkOptionCLParser  #14 (line in Coconut source)
from prelude.Test.Tasty.Options import safeRead  #14 (line in Coconut source)
from prelude.Test.Tasty.Options import safeReadBool  #14 (line in Coconut source)
from prelude.Test.Tasty.Providers import IsTest  #24 (line in Coconut source)
from prelude.Test.Tasty.Providers import Progress  #24 (line in Coconut source)
from prelude.Test.Tasty.Providers import Result  #24 (line in Coconut source)
from prelude.Test.Tasty.Providers import testFailed  #24 (line in Coconut source)
from prelude.Test.Tasty.Providers import testPassed  #24 (line in Coconut source)


class AcceptTests(_coconut.NamedTuple("AcceptTests", [("accepted", 'bool')]), IsOption):  #27 (line in Coconut source)
    """
    newtype AcceptTests = AcceptTests Bool
    -- whether to write what the tests give to their files
    """  #31 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('accepted',)  #27 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        accepted: bool  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (accepted,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #27 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #27 (line in Coconut source)
        __iter_getitem__ = None  #27 (line in Coconut source)
    __optionName__ = "accept"  #32 (line in Coconut source)
    __optionHelp__ = "Accept current results of golden tests"  #33 (line in Coconut source)

    @staticmethod  #35 (line in Coconut source)
    def __defaultValue__() -> AcceptTests:  #36 (line in Coconut source)
        return AcceptTests(False)  #36 (line in Coconut source)


    @staticmethod  #38 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[AcceptTests]:  #39 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #39 (line in Coconut source)
            AcceptTests,  #40 (line in Coconut source)
            safeReadBool(text))  #39 (line in Coconut source)


    @classmethod  #43 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser[T.Any]:  #44 (line in Coconut source)
        return _coconut_tail_call_of(mkFlagCLParser)(idm, AcceptTests(True))  #44 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('accepted',))  #44 (line in Coconut source)

class NoCreateFile(_coconut.NamedTuple("NoCreateFile", [("forbidden", 'bool')]), IsOption):  #47 (line in Coconut source)
    """
    newtype NoCreateFile = NoCreateFile Bool
    -- whether it's an error for a golden file not to exist, rather than a reason to make it
    """  #51 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('forbidden',)  #47 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #47 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #47 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        forbidden: bool  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (forbidden,) = _coconut.data_field_getters(1)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #47 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #47 (line in Coconut source)
        __iter_getitem__ = None  #47 (line in Coconut source)
    __optionName__ = "no-create"  #52 (line in Coconut source)
    __optionHelp__ = "Error when golden file does not exist"  #53 (line in Coconut source)

    @staticmethod  #55 (line in Coconut source)
    def __defaultValue__() -> NoCreateFile:  #56 (line in Coconut source)
        return NoCreateFile(False)  #56 (line in Coconut source)


    @staticmethod  #58 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[NoCreateFile]:  #59 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #59 (line in Coconut source)
            NoCreateFile,  #60 (line in Coconut source)
            safeReadBool(text))  #59 (line in Coconut source)


    @classmethod  #63 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser[T.Any]:  #64 (line in Coconut source)
        return _coconut_tail_call_of(mkFlagCLParser)(  #64 (line in Coconut source)
            idm, NoCreateFile(True))  #65 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('forbidden',))  #64 (line in Coconut source)

class SizeCutoff(_coconut.NamedTuple("SizeCutoff", [("getSizeCutoff", 'int')]), IsOption):  #69 (line in Coconut source)
    """
    newtype SizeCutoff = SizeCutoff {getSizeCutoff :: Int64}
    -- how many bytes of a test's output to show, 1000 unless it's set
    """  #73 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('getSizeCutoff',)  #69 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #69 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #69 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        getSizeCutoff: int  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getSizeCutoff,) = _coconut.data_field_getters(1)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #69 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #69 (line in Coconut source)
        __iter_getitem__ = None  #69 (line in Coconut source)
    __optionName__ = "size-cutoff"  #74 (line in Coconut source)
    __optionHelp__ = "hide golden test output if it's larger than n bytes"  #75 (line in Coconut source)

    @staticmethod  #77 (line in Coconut source)
    def __defaultValue__() -> SizeCutoff:  #78 (line in Coconut source)
        return SizeCutoff(1000)  #78 (line in Coconut source)


    @staticmethod  #80 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    def __showDefaultValue__(x: SizeCutoff) -> Maybe[str]:  #81 (line in Coconut source)
        return _coconut_tail_call_of(Just)(str(x.getSizeCutoff))  #81 (line in Coconut source)


    @staticmethod  #83 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[SizeCutoff]:  #84 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(SizeCutoff, safeRead(int, text.replace("_", "")))  #85 (line in Coconut source)


    @classmethod  #88 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser[T.Any]:  #89 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls, metavar("n"))  #89 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getSizeCutoff',))  #89 (line in Coconut source)

@deriving(Ord)  #92 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('DeleteOutputFile'))  #93 (line in Coconut source)
class _coconut_union_DeleteOutputFile(_coconut.union_base, IsOption):  #93 (line in Coconut source)
    """
    data DeleteOutputFile = Never | OnPass | Always
    -- when to delete the output file of a test that has one
    """  #97 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    if TYPE_CHECKING:  #93 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Never], _coconut.typing.Type[OnPass], _coconut.typing.Type[Always]], ...]]'  #93 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DeleteOutputFile]]'  #93 (line in Coconut source)
    else:  #93 (line in Coconut source)
        _coconut_union_variants = ('Never', 'OnPass', 'Always')  #93 (line in Coconut source)
    __optionName__ = "delete-output"  #103 (line in Coconut source)
    __optionHelp__ = "If there is a golden file, when to delete output files"  #104 (line in Coconut source)

    @staticmethod  #106 (line in Coconut source)
    def __defaultValue__() -> DeleteOutputFile:  #107 (line in Coconut source)
        return Never()  #107 (line in Coconut source)


    @staticmethod  #109 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    def __showDefaultValue__(x: DeleteOutputFile) -> Maybe[str]:  #110 (line in Coconut source)
        return _coconut_tail_call_of(Just)(  #110 (line in Coconut source)
            type(x).__name__.lower())  #111 (line in Coconut source)


    @staticmethod  #114 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[DeleteOutputFile]:  #115 (line in Coconut source)
        return _coconut_tail_call_of(listToMaybe)(  #116 (line in Coconut source)
            (made()  #117 (line in Coconut source)
            for made in (Never, OnPass, Always)  #118 (line in Coconut source)
            if made.__name__.lower() == text.lower()))  #119 (line in Coconut source)


    @classmethod  #122 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser[T.Any]:  #123 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(  #123 (line in Coconut source)
            DeleteOutputFile, metavar("never|onpass|always"))  #124 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #93 (line in Coconut source)
class Never(_coconut_union_DeleteOutputFile, _coconut.collections.namedtuple("Never", ()), _coconut.union_variant, IsOption):  #98 (line in Coconut source)
    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ()  #98 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #98 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #98 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #98 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #98 (line in Coconut source)
        __iter_getitem__ = None  #98 (line in Coconut source)

class OnPass(_coconut_union_DeleteOutputFile, _coconut.collections.namedtuple("OnPass", ()), _coconut.union_variant, IsOption):  #99 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ()  #99 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #99 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #99 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #99 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #99 (line in Coconut source)
        __iter_getitem__ = None  #99 (line in Coconut source)

class Always(_coconut_union_DeleteOutputFile, _coconut.collections.namedtuple("Always", ()), _coconut.union_variant, IsOption):  #100 (line in Coconut source)
    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ()  #100 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #100 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #100 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #100 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #100 (line in Coconut source)
        __iter_getitem__ = None  #100 (line in Coconut source)


if TYPE_CHECKING:  #93 (line in Coconut source)
    DeleteOutputFile: _coconut.typing.TypeAlias = Never | OnPass | Always  #93 (line in Coconut source)
else:  #93 (line in Coconut source)
    _coconut_union_DeleteOutputFile.__union_variants__ = (Never, OnPass, Always)  #93 (line in Coconut source)
    _coconut_union_DeleteOutputFile.__union__ = _coconut_union_DeleteOutputFile  #93 (line in Coconut source)
    DeleteOutputFile = _coconut_union_DeleteOutputFile  #93 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #128 (line in Coconut source)
if TYPE_CHECKING:  #128 (line in Coconut source)
    class _coconut_data_fields_Golden(_coconut.typing.Tuple['IO[_coconut_typevar_A_0]', 'IO[_coconut_typevar_A_0]', '_coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], IO[Maybe[str]]]', '_coconut.typing.Callable[[_coconut_typevar_A_0], IO[T.Any]]', 'IO[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #128 (line in Coconut source)
        __match_args__ = ('golden', 'tested', 'compared', 'update', 'delete')  #128 (line in Coconut source)
        def __new__(cls,  #128 (line in Coconut source)
            golden: 'IO[_coconut_typevar_A_0]',  #129 (line in Coconut source)
            tested: 'IO[_coconut_typevar_A_0]',  #130 (line in Coconut source)
            compared: '_coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], IO[Maybe[str]]]',  #131 (line in Coconut source)
            update: '_coconut.typing.Callable[[_coconut_typevar_A_0], IO[T.Any]]',  #132 (line in Coconut source)
            delete: 'IO[T.Any]'):  #133 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def golden(self) -> 'IO[_coconut_typevar_A_0]':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def tested(self) -> 'IO[_coconut_typevar_A_0]':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def compared(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], IO[Maybe[str]]]':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def update(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], IO[T.Any]]':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def delete(self) -> 'IO[T.Any]':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    class _coconut_data_fields_Golden(_coconut.NamedTuple("Golden", [("golden", 'IO[_coconut_typevar_A_0]'), ("tested", 'IO[_coconut_typevar_A_0]'), ("compared", '_coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], IO[Maybe[str]]]'), ("update", '_coconut.typing.Callable[[_coconut_typevar_A_0], IO[T.Any]]'), ("delete", 'IO[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #128 (line in Coconut source)
        __slots__ = ()  #128 (line in Coconut source)
class Golden(_coconut_data_fields_Golden[_coconut_typevar_A_0],  #128 (line in Coconut source)
    IsTest, _coconut.typing.Generic[_coconut_typevar_A_0]):  #134 (line in Coconut source)
    """
    data Golden = forall a. Golden (IO a) (IO a) (a -> a -> IO (Maybe String)) (a -> IO ()) (IO ())
    -- how to get the right value and the one to test, what's wrong if they
    --  differ, how to make the second one the right one, and how to delete
    --  the output that it came from
    """  #140 (line in Coconut source)
    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('golden', 'tested', 'compared', 'update', 'delete')  #128 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #128 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #128 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        golden: IO[_coconut_typevar_A_0]  #128 (line in Coconut source)
        tested: IO[_coconut_typevar_A_0]  #128 (line in Coconut source)
        compared: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], IO[Maybe[str]]]  #128 (line in Coconut source)
        update: _coconut.typing.Callable[[_coconut_typevar_A_0], IO[T.Any]]  #128 (line in Coconut source)
        delete: IO[T.Any]  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (golden, tested, compared, update, delete,) = _coconut.data_field_getters(5)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #128 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #128 (line in Coconut source)
        __iter_getitem__ = None  #128 (line in Coconut source)
    __testOptions__ = (  #141 (line in Coconut source)
        Option(AcceptTests),  #142 (line in Coconut source)
        Option(NoCreateFile),  #143 (line in Coconut source)
        Option(SizeCutoff),  #144 (line in Coconut source)
        Option(DeleteOutputFile))  #145 (line in Coconut source)

    @_coconut_tco  #148 (line in Coconut source)
    def __run__(  #148 (line in Coconut source)
        self,  #149 (line in Coconut source)
        options: OptionSet,  #150 (line in Coconut source)
        report: _coconut.typing.Callable[[Progress], IO[T.Any]]  #151 (line in Coconut source)
        ) -> IO[Result]:  #152 (line in Coconut source)
        return _coconut_tail_call_of(runGolden)(self, options)  #152 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('golden', 'tested', 'compared', 'update', 'delete'))  #148 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #156 (line in Coconut source)

@do  #155 (line in Coconut source)
@_coconut_lazy_annotated  #156 (line in Coconut source)
async def runGolden(test: Golden[_coconut_typevar_A_1], options: OptionSet) -> IO[Result]:  #156 (line in Coconut source)
    """
    runGolden :: Golden -> OptionSet -> IO Result
    """  #159 (line in Coconut source)
    delete: DeleteOutputFile = lookupOption(DeleteOutputFile, options)  #160 (line in Coconut source)

    @_coconut_tco  #162 (line in Coconut source)
    def deleted_if(passed: bool, result: Result) -> IO[Result]:  #162 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(const(result),  #164 (line in Coconut source)
            when(delete == Always() or (passed and delete == OnPass()), test.delete))  #163 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleted_if, None, lambda: {"bool": lambda: bool, "Result": lambda: Result, "IO": lambda: IO})  #162 (line in Coconut source)


    @_coconut_tco  #167 (line in Coconut source)
    def updated(new: _coconut_typevar_A_1, message: str) -> IO[Result]:  #167 (line in Coconut source)
        return _coconut_tail_call_of((bind))(test.update(new), (lambda _: deleted_if(True, testPassed(message))))  #168 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(updated, None, lambda: {"_coconut_typevar_A_1": lambda: _coconut_typevar_A_1, "str": lambda: str, "IO": lambda: IO, "Result": lambda: Result})  #167 (line in Coconut source)


    _coconut_case_match_to_0 = await try_(test.tested)  #170 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #171 (line in Coconut source)
    if TYPE_CHECKING:  #171 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #171 (line in Coconut source)
        _coconut_match_set_name_err = _coconut.unmatched  #171 (line in Coconut source)
        err = _coconut.unmatched  #171 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #171 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #171 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #171 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_0[0]  #171 (line in Coconut source)
            _coconut_case_match_check_0 = True  #171 (line in Coconut source)
    if _coconut_case_match_check_0:  #171 (line in Coconut source)
        err = _coconut_match_set_name_err  #171 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #171 (line in Coconut source)
        return pure(testFailed(displayException(err)))  #172 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #173 (line in Coconut source)
        if TYPE_CHECKING:  #173 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #173 (line in Coconut source)
            _coconut_match_set_name_new = _coconut.unmatched  #173 (line in Coconut source)
            new = _coconut.unmatched  #173 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #173 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #173 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_temp_1[0]  #173 (line in Coconut source)
                _coconut_case_match_check_0 = True  #173 (line in Coconut source)
        if _coconut_case_match_check_0:  #173 (line in Coconut source)
            new = _coconut_match_set_name_new  #173 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #173 (line in Coconut source)
            _coconut_case_match_to_1 = await try_(test.golden)  #174 (line in Coconut source)
            if not TYPE_CHECKING:  #175 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_3 = _coconut_sentinel  #175 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #175 (line in Coconut source)
            if not TYPE_CHECKING:  #175 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))  #175 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #175 (line in Coconut source)
                if TYPE_CHECKING:  #175 (line in Coconut source)
                    _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #175 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #175 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #175 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #175 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_2[0]  #175 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_4, FileNotFoundError):  #175 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_4, FileNotFoundError, 'FileNotFoundError', 0)  # type: _coconut_matched_fields  #175 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #175 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #175 (line in Coconut source)
                if _coconut_case_match_check_1 and not (lookupOption(NoCreateFile, options  #175 (line in Coconut source)
                    ).forbidden):  #177 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #175 (line in Coconut source)
                    if not TYPE_CHECKING:  #175 (line in Coconut source)
                        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))  #175 (line in Coconut source)

            if _coconut_case_match_check_1 is True:  #175 (line in Coconut source)
                if TYPE_CHECKING:  #175 (line in Coconut source)
                    assert lookupOption(  #175 (line in Coconut source)
                        NoCreateFile, options  #176 (line in Coconut source)
                        ).forbidden  #177 (line in Coconut source)
                return pure(  #178 (line in Coconut source)
                    testFailed(  #179 (line in Coconut source)
                        "Golden file does not exist; --no-create flag specified"))  #180 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #183 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #183 (line in Coconut source)
                    if TYPE_CHECKING:  #183 (line in Coconut source)
                        _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #183 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #183 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_2 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #183 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #183 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_5[0]  #183 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_match_temp_3 is _coconut_match_temp_6 or _coconut.isinstance(_coconut_match_temp_6, FileNotFoundError)):  #183 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, FileNotFoundError, 'FileNotFoundError', 0) if TYPE_CHECKING or _coconut_match_temp_3 is not _coconut_match_temp_6 else _coconut_match_temp_6  # type: _coconut_matched_fields  #183 (line in Coconut source)
                                if _coconut_match_temp_7 is not None:  #183 (line in Coconut source)
                                    _coconut_case_match_check_1 = True  #183 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #183 (line in Coconut source)
                    return updated(new, "Golden file did not exist; created")  #184 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #185 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #185 (line in Coconut source)
                    if TYPE_CHECKING:  #185 (line in Coconut source)
                        _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #185 (line in Coconut source)
                        _coconut_match_set_name_problem = _coconut.unmatched  #185 (line in Coconut source)
                        problem = _coconut.unmatched  #185 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #185 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_2 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #185 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #185 (line in Coconut source)
                            _coconut_match_set_name_problem = _coconut_match_temp_8[0]  #185 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #185 (line in Coconut source)
                    if _coconut_case_match_check_1:  #185 (line in Coconut source)
                        problem = _coconut_match_set_name_problem  #185 (line in Coconut source)
                    if _coconut_case_match_check_1 and not ((_coconut.isinstance)(problem, OSError)):  #185 (line in Coconut source)
                        _coconut_case_match_check_1 = False  #185 (line in Coconut source)
                        if not TYPE_CHECKING:  #185 (line in Coconut source)
                            _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))  #185 (line in Coconut source)

                if _coconut_case_match_check_1 is True:  #185 (line in Coconut source)
                    if TYPE_CHECKING:  #185 (line in Coconut source)
                        assert (_coconut.isinstance)(problem, OSError)  #185 (line in Coconut source)
                    return throwIO(problem)  #186 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #187 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #187 (line in Coconut source)
                    if TYPE_CHECKING:  #187 (line in Coconut source)
                        _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #187 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut.unmatched  #187 (line in Coconut source)
                        other = _coconut.unmatched  #187 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #187 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_2 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #187 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #187 (line in Coconut source)
                            _coconut_match_set_name_other = _coconut_match_temp_9[0]  #187 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #187 (line in Coconut source)
                    if _coconut_case_match_check_1:  #187 (line in Coconut source)
                        other = _coconut_match_set_name_other  #187 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #187 (line in Coconut source)
                    return updated(  #188 (line in Coconut source)
                        new,  #189 (line in Coconut source)
                        "Accepted the new version. Was failing with exception:\n" + displayException(  #190 (line in Coconut source)
                            other))  #191 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #194 (line in Coconut source)
                if TYPE_CHECKING:  #194 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #194 (line in Coconut source)
                    _coconut_match_set_name_golden = _coconut.unmatched  #194 (line in Coconut source)
                    golden = _coconut.unmatched  #194 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #194 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #194 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #194 (line in Coconut source)
                        _coconut_match_set_name_golden = _coconut_match_temp_10[0]  #194 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #194 (line in Coconut source)
                if _coconut_case_match_check_1:  #194 (line in Coconut source)
                    golden = _coconut_match_set_name_golden  #194 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #194 (line in Coconut source)
                    _coconut_case_match_to_2 = await test.compared(golden, new)  #195 (line in Coconut source)
                    if not TYPE_CHECKING:  #196 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_sentinel  #196 (line in Coconut source)
                    _coconut_case_match_check_2 = False  # type: _coconut.bool  #196 (line in Coconut source)
                    if TYPE_CHECKING:  #196 (line in Coconut source)
                        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #196 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #196 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #196 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #196 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #196 (line in Coconut source)
                    if _coconut_case_match_check_2 is True:  #196 (line in Coconut source)
                        return deleted_if(True, testPassed(""))  #197 (line in Coconut source)
                    if _coconut_case_match_check_2 is False:  #198 (line in Coconut source)
                        if TYPE_CHECKING:  #198 (line in Coconut source)
                            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #198 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #198 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #198 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #198 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #198 (line in Coconut source)
                        if _coconut_case_match_check_2 and not (lookupOption(AcceptTests, options).accepted):  #198 (line in Coconut source)
                            _coconut_case_match_check_2 = False  #198 (line in Coconut source)

                        if _coconut_case_match_check_2 is True:  #198 (line in Coconut source)
                            if TYPE_CHECKING:  #198 (line in Coconut source)
                                assert lookupOption(AcceptTests, options).accepted  #198 (line in Coconut source)
                            return updated(new, "Accepted the new version")  #199 (line in Coconut source)
                    if _coconut_case_match_check_2 is False:  #200 (line in Coconut source)
                        if TYPE_CHECKING:  #200 (line in Coconut source)
                            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #200 (line in Coconut source)
                            _coconut_match_set_name_reason = _coconut.unmatched  #200 (line in Coconut source)
                            reason = _coconut.unmatched  #200 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_11 is _coconut_case_match_to_2 or _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #200 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_11 is not _coconut_case_match_to_2 else _coconut_case_match_to_2  # type: _coconut_matched_fields  #200 (line in Coconut source)
                            if _coconut_match_temp_13 is not None:  #200 (line in Coconut source)
                                _coconut_match_set_name_reason = _coconut_match_temp_13[0]  #200 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #200 (line in Coconut source)
                        if _coconut_case_match_check_2:  #200 (line in Coconut source)
                            reason = _coconut_match_set_name_reason  #200 (line in Coconut source)
                        if _coconut_case_match_check_2 is True:  #200 (line in Coconut source)
                            return deleted_if(False, testFailed(reason))  #201 (line in Coconut source)


                    if _coconut_case_match_check_2 is False:  #195 (line in Coconut source)
                        if TYPE_CHECKING:  #195 (line in Coconut source)
                            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #195 (line in Coconut source)
                            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #195 (line in Coconut source)
                                _coconut.match_already_handled()  #195 (line in Coconut source)
                            else:  #195 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_case_match_to_2)  #195 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_case_match_to_2)  #195 (line in Coconut source)

                else:  #174 (line in Coconut source)
                    if TYPE_CHECKING:  #174 (line in Coconut source)
                        _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #174 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #174 (line in Coconut source)
                            _coconut.match_already_handled()  #174 (line in Coconut source)
                        else:  #174 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_1)  #174 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_1)  #174 (line in Coconut source)

        else:  #170 (line in Coconut source)
            if TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #170 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #170 (line in Coconut source)
                    _coconut.match_already_handled()  #170 (line in Coconut source)
                else:  #170 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #170 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #170 (line in Coconut source)


__all__ = [  #204 (line in Coconut source)
    "Golden",  #205 (line in Coconut source)
    "AcceptTests",  #206 (line in Coconut source)
    "NoCreateFile",  #207 (line in Coconut source)
    "SizeCutoff",  #208 (line in Coconut source)
    "DeleteOutputFile",  #209 (line in Coconut source)
    "runGolden",  #210 (line in Coconut source)
    "Never",  #211 (line in Coconut source)
    "OnPass",  #212 (line in Coconut source)
    "Always"]  #213 (line in Coconut source)
