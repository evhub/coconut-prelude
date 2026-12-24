#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcc04bf60

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Test/Tasty/Golden/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Test.Tasty.Golden.Internal (from the tasty-golden package): tests that compare with a file, and their options."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)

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
from prelude.Test.Tasty.Providers import IsTest  #17 (line in Coconut source)
from prelude.Test.Tasty.Providers import Progress  #17 (line in Coconut source)
from prelude.Test.Tasty.Providers import Result  #17 (line in Coconut source)
from prelude.Test.Tasty.Providers import testFailed  #17 (line in Coconut source)
from prelude.Test.Tasty.Providers import testPassed  #17 (line in Coconut source)


class AcceptTests(_coconut.typing.NamedTuple("AcceptTests", [("accepted", 'bool')]), IsOption):  #20 (line in Coconut source)
    """
    newtype AcceptTests = AcceptTests Bool
    -- whether to write what the tests give to their files
    """  #24 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('accepted',)  #20 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        accepted: bool  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (accepted,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    __optionName__ = "accept"  #25 (line in Coconut source)
    __optionHelp__ = "Accept current results of golden tests"  #26 (line in Coconut source)

    @staticmethod  #28 (line in Coconut source)
    def __defaultValue__() -> AcceptTests:  #29 (line in Coconut source)
        return AcceptTests(False)  #29 (line in Coconut source)


    @staticmethod  #31 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[AcceptTests]:  #32 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(AcceptTests, safeReadBool(text))  #32 (line in Coconut source)


    @classmethod  #34 (line in Coconut source)
    @_coconut_tco  #35 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser[T.Any]:  #35 (line in Coconut source)
        return _coconut_tail_call_of(mkFlagCLParser)(idm, AcceptTests(True))  #35 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('accepted',))  #35 (line in Coconut source)

class NoCreateFile(_coconut.typing.NamedTuple("NoCreateFile", [("forbidden", 'bool')]), IsOption):  #38 (line in Coconut source)
    """
    newtype NoCreateFile = NoCreateFile Bool
    -- whether it's an error for a golden file not to exist, rather than a reason to make it
    """  #42 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('forbidden',)  #38 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #38 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #38 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        forbidden: bool  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (forbidden,) = _coconut.data_field_getters(1)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    __optionName__ = "no-create"  #43 (line in Coconut source)
    __optionHelp__ = "Error when golden file does not exist"  #44 (line in Coconut source)

    @staticmethod  #46 (line in Coconut source)
    def __defaultValue__() -> NoCreateFile:  #47 (line in Coconut source)
        return NoCreateFile(False)  #47 (line in Coconut source)


    @staticmethod  #49 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[NoCreateFile]:  #50 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(NoCreateFile, safeReadBool(text))  #50 (line in Coconut source)


    @classmethod  #52 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser[T.Any]:  #53 (line in Coconut source)
        return _coconut_tail_call_of(mkFlagCLParser)(idm, NoCreateFile(True))  #53 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('forbidden',))  #53 (line in Coconut source)

class SizeCutoff(_coconut.typing.NamedTuple("SizeCutoff", [("getSizeCutoff", 'int')]), IsOption):  #56 (line in Coconut source)
    """
    newtype SizeCutoff = SizeCutoff {getSizeCutoff :: Int64}
    -- how many bytes of a test's output to show, 1000 unless it's set
    """  #60 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('getSizeCutoff',)  #56 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #56 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #56 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        getSizeCutoff: int  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getSizeCutoff,) = _coconut.data_field_getters(1)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    __optionName__ = "size-cutoff"  #61 (line in Coconut source)
    __optionHelp__ = "hide golden test output if it's larger than n bytes"  #62 (line in Coconut source)

    @staticmethod  #64 (line in Coconut source)
    def __defaultValue__() -> SizeCutoff:  #65 (line in Coconut source)
        return SizeCutoff(1000)  #65 (line in Coconut source)


    @staticmethod  #67 (line in Coconut source)
    @_coconut_tco  #68 (line in Coconut source)
    def __showDefaultValue__(x: SizeCutoff) -> Maybe[str]:  #68 (line in Coconut source)
        return _coconut_tail_call_of(Just)(str(x.getSizeCutoff))  #68 (line in Coconut source)


    @staticmethod  #70 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[SizeCutoff]:  #71 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(SizeCutoff, safeRead(int, text.replace("_", "")))  #71 (line in Coconut source)


    @classmethod  #73 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser[T.Any]:  #74 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(cls, metavar("n"))  #74 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getSizeCutoff',))  #74 (line in Coconut source)

@deriving(Ord)  #77 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('DeleteOutputFile'))  #78 (line in Coconut source)
class _coconut_union_DeleteOutputFile(_coconut.union_base, IsOption):  #78 (line in Coconut source)
    """
    data DeleteOutputFile = Never | OnPass | Always
    -- when to delete the output file of a test that has one
    """  #82 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    if TYPE_CHECKING:  #78 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Never], _coconut.typing.Type[OnPass], _coconut.typing.Type[Always]], ...]]'  #78 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DeleteOutputFile]]'  #78 (line in Coconut source)
    else:  #78 (line in Coconut source)
        _coconut_union_variants = ('Never', 'OnPass', 'Always')  #78 (line in Coconut source)
    __optionName__ = "delete-output"  #88 (line in Coconut source)
    __optionHelp__ = "If there is a golden file, when to delete output files"  #89 (line in Coconut source)

    @staticmethod  #91 (line in Coconut source)
    def __defaultValue__() -> DeleteOutputFile:  #92 (line in Coconut source)
        return Never()  #92 (line in Coconut source)


    @staticmethod  #94 (line in Coconut source)
    @_coconut_tco  #95 (line in Coconut source)
    def __showDefaultValue__(x: DeleteOutputFile) -> Maybe[str]:  #95 (line in Coconut source)
        return _coconut_tail_call_of(Just)(type(x).__name__.lower())  #95 (line in Coconut source)


    @staticmethod  #97 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def __parseValue__(text: str) -> Maybe[DeleteOutputFile]:  #98 (line in Coconut source)
        return _coconut_tail_call_of(listToMaybe)((made() for made in (Never, OnPass, Always) if made.__name__.lower() == text.lower()))  #99 (line in Coconut source)


    @classmethod  #101 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    def __optionCLParser__(cls) -> Parser[T.Any]:  #102 (line in Coconut source)
        return _coconut_tail_call_of(mkOptionCLParser)(  #102 (line in Coconut source)
            DeleteOutputFile, metavar("never|onpass|always"))  #103 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #78 (line in Coconut source)
class Never(_coconut_union_DeleteOutputFile, _coconut.collections.namedtuple("Never", ()), _coconut.union_variant, IsOption):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ()  #83 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #83 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #83 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)

class OnPass(_coconut_union_DeleteOutputFile, _coconut.collections.namedtuple("OnPass", ()), _coconut.union_variant, IsOption):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ()  #84 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #84 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #84 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)

class Always(_coconut_union_DeleteOutputFile, _coconut.collections.namedtuple("Always", ()), _coconut.union_variant, IsOption):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ()  #85 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #85 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #85 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)


if TYPE_CHECKING:  #78 (line in Coconut source)
    DeleteOutputFile = Never | OnPass | Always  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    _coconut_union_DeleteOutputFile.__union_variants__ = (Never, OnPass, Always)  #78 (line in Coconut source)
    _coconut_union_DeleteOutputFile.__union__ = _coconut_union_DeleteOutputFile  #78 (line in Coconut source)
    DeleteOutputFile = _coconut_union_DeleteOutputFile  #78 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #107 (line in Coconut source)
if TYPE_CHECKING:  #107 (line in Coconut source)
    class _coconut_data_fields_Golden(_coconut.typing.Tuple['IO[_coconut_typevar_A_0]', 'IO[_coconut_typevar_A_0]', '_coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], IO[Maybe[str]]]', '_coconut.typing.Callable[[_coconut_typevar_A_0], IO[T.Any]]', 'IO[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #107 (line in Coconut source)
        __match_args__ = ('golden', 'tested', 'compared', 'update', 'delete')  #107 (line in Coconut source)
        def __new__(cls,  #107 (line in Coconut source)
            golden: 'IO[_coconut_typevar_A_0]',  #108 (line in Coconut source)
            tested: 'IO[_coconut_typevar_A_0]',  #109 (line in Coconut source)
            compared: '_coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], IO[Maybe[str]]]',  #110 (line in Coconut source)
            update: '_coconut.typing.Callable[[_coconut_typevar_A_0], IO[T.Any]]',  #111 (line in Coconut source)
            delete: 'IO[T.Any]'):  #112 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #107 (line in Coconut source)
        @_coconut.property  #107 (line in Coconut source)
        def golden(self) -> 'IO[_coconut_typevar_A_0]':  #107 (line in Coconut source)
            raise _coconut.NotImplementedError()  #107 (line in Coconut source)
        @_coconut.property  #107 (line in Coconut source)
        def tested(self) -> 'IO[_coconut_typevar_A_0]':  #107 (line in Coconut source)
            raise _coconut.NotImplementedError()  #107 (line in Coconut source)
        @_coconut.property  #107 (line in Coconut source)
        def compared(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], IO[Maybe[str]]]':  #107 (line in Coconut source)
            raise _coconut.NotImplementedError()  #107 (line in Coconut source)
        @_coconut.property  #107 (line in Coconut source)
        def update(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], IO[T.Any]]':  #107 (line in Coconut source)
            raise _coconut.NotImplementedError()  #107 (line in Coconut source)
        @_coconut.property  #107 (line in Coconut source)
        def delete(self) -> 'IO[T.Any]':  #107 (line in Coconut source)
            raise _coconut.NotImplementedError()  #107 (line in Coconut source)
else:  #107 (line in Coconut source)
    class _coconut_data_fields_Golden(_coconut.typing.NamedTuple("Golden", [("golden", 'IO[_coconut_typevar_A_0]'), ("tested", 'IO[_coconut_typevar_A_0]'), ("compared", '_coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], IO[Maybe[str]]]'), ("update", '_coconut.typing.Callable[[_coconut_typevar_A_0], IO[T.Any]]'), ("delete", 'IO[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #107 (line in Coconut source)
        __slots__ = ()  #107 (line in Coconut source)
class Golden(_coconut_data_fields_Golden[_coconut_typevar_A_0],  #107 (line in Coconut source)
    IsTest, _coconut.typing.Generic[_coconut_typevar_A_0]):  #113 (line in Coconut source)
    """
    data Golden = forall a. Golden (IO a) (IO a) (a -> a -> IO (Maybe String)) (a -> IO ()) (IO ())
    -- how to get the right value and the one to test, what's wrong if they
    --  differ, how to make the second one the right one, and how to delete
    --  the output that it came from
    """  #119 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('golden', 'tested', 'compared', 'update', 'delete')  #107 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #107 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #107 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        golden: IO[_coconut_typevar_A_0]  #107 (line in Coconut source)
        tested: IO[_coconut_typevar_A_0]  #107 (line in Coconut source)
        compared: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_A_0], IO[Maybe[str]]]  #107 (line in Coconut source)
        update: _coconut.typing.Callable[[_coconut_typevar_A_0], IO[T.Any]]  #107 (line in Coconut source)
        delete: IO[T.Any]  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (golden, tested, compared, update, delete,) = _coconut.data_field_getters(5)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)
    __testOptions__ = (Option(AcceptTests), Option(NoCreateFile), Option(SizeCutoff), Option(DeleteOutputFile))  #120 (line in Coconut source)

    @_coconut_tco  #122 (line in Coconut source)
    def __run__(self, options: OptionSet, report: _coconut.typing.Callable[[Progress], IO[T.Any]]) -> IO[Result]:  #122 (line in Coconut source)
        return _coconut_tail_call_of(runGolden)(self, options)  #122 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('golden', 'tested', 'compared', 'update', 'delete'))  #122 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #125 (line in Coconut source)

@do  #125 (line in Coconut source)
async def runGolden(test: Golden[_coconut_typevar_A_1], options: OptionSet) -> IO[Result]:  #126 (line in Coconut source)
    """
    runGolden :: Golden -> OptionSet -> IO Result
    """  #129 (line in Coconut source)
    delete: DeleteOutputFile = lookupOption(DeleteOutputFile, options)  #130 (line in Coconut source)

    @_coconut_tco  #132 (line in Coconut source)
    def deleted_if(passed: bool, result: Result) -> IO[Result]:  #132 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(const(result), when(delete == Always() or (passed and delete == OnPass()), test.delete))  #133 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleted_if, None, lambda: {"bool": lambda: bool, "Result": lambda: Result, "IO": lambda: IO})  #132 (line in Coconut source)


    @_coconut_tco  #135 (line in Coconut source)
    def updated(new: _coconut_typevar_A_1, message: str) -> IO[Result]:  #135 (line in Coconut source)
        return _coconut_tail_call_of((bind))(test.update(new), (lambda _: deleted_if(True, testPassed(message))))  #136 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(updated, None, lambda: {"_coconut_typevar_A_1": lambda: _coconut_typevar_A_1, "str": lambda: str, "IO": lambda: IO, "Result": lambda: Result})  #135 (line in Coconut source)


    _coconut_case_match_to_0 = await try_(test.tested)  #138 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #139 (line in Coconut source)
    if TYPE_CHECKING:  #139 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #139 (line in Coconut source)
        _coconut_match_set_name_err = _coconut_sentinel  #139 (line in Coconut source)
        err = _coconut_sentinel  #139 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #139 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #139 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_0[0]  #139 (line in Coconut source)
            _coconut_case_match_check_0 = True  #139 (line in Coconut source)
    if _coconut_case_match_check_0:  #139 (line in Coconut source)
        err = _coconut_match_set_name_err  #139 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #139 (line in Coconut source)
        return pure(testFailed(displayException(err)))  #140 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #141 (line in Coconut source)
        if TYPE_CHECKING:  #141 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #141 (line in Coconut source)
            _coconut_match_set_name_new = _coconut_sentinel  #141 (line in Coconut source)
            new = _coconut_sentinel  #141 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right):  #141 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #141 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #141 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_temp_1[0]  #141 (line in Coconut source)
                _coconut_case_match_check_0 = True  #141 (line in Coconut source)
        if _coconut_case_match_check_0:  #141 (line in Coconut source)
            new = _coconut_match_set_name_new  #141 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #141 (line in Coconut source)
            _coconut_case_match_to_1 = await try_(test.golden)  #142 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #143 (line in Coconut source)
            if TYPE_CHECKING:  #143 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #143 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Left):  #143 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #143 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #143 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2[0]  #143 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, FileNotFoundError):  #143 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, FileNotFoundError, 'FileNotFoundError', 0)  # type: _coconut_matched_fields  #143 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #143 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #143 (line in Coconut source)
            if _coconut_case_match_check_1 and not (lookupOption(NoCreateFile, options).forbidden):  #143 (line in Coconut source)
                _coconut_case_match_check_1 = False  #143 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #143 (line in Coconut source)
                if TYPE_CHECKING:  #143 (line in Coconut source)
                    assert lookupOption(NoCreateFile, options).forbidden  #143 (line in Coconut source)
                return pure(testFailed("Golden file does not exist; --no-create flag specified"))  #144 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #145 (line in Coconut source)
                if TYPE_CHECKING:  #145 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #145 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Left):  #145 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #145 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #145 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[0]  #145 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, FileNotFoundError):  #145 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, FileNotFoundError, 'FileNotFoundError', 0)  # type: _coconut_matched_fields  #145 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #145 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #145 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #145 (line in Coconut source)
                    return updated(new, "Golden file did not exist; created")  #146 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #147 (line in Coconut source)
                if TYPE_CHECKING:  #147 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #147 (line in Coconut source)
                    _coconut_match_set_name_problem = _coconut_sentinel  #147 (line in Coconut source)
                    problem = _coconut_sentinel  #147 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Left):  #147 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #147 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #147 (line in Coconut source)
                        _coconut_match_set_name_problem = _coconut_match_temp_8[0]  #147 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #147 (line in Coconut source)
                if _coconut_case_match_check_1:  #147 (line in Coconut source)
                    problem = _coconut_match_set_name_problem  #147 (line in Coconut source)
                if _coconut_case_match_check_1 and not ((isinstance)(problem, OSError)):  #147 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #147 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #147 (line in Coconut source)
                    if TYPE_CHECKING:  #147 (line in Coconut source)
                        assert (isinstance)(problem, OSError)  #147 (line in Coconut source)
                    return throwIO(problem)  #148 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #149 (line in Coconut source)
                if TYPE_CHECKING:  #149 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #149 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_sentinel  #149 (line in Coconut source)
                    other = _coconut_sentinel  #149 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Left):  #149 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #149 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #149 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_9[0]  #149 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #149 (line in Coconut source)
                if _coconut_case_match_check_1:  #149 (line in Coconut source)
                    other = _coconut_match_set_name_other  #149 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #149 (line in Coconut source)
                    return updated(  #150 (line in Coconut source)
                        new, "Accepted the new version. Was failing with exception:\n" + displayException(other))  #151 (line in Coconut source)
            if _coconut_case_match_check_1 is False:  #153 (line in Coconut source)
                if TYPE_CHECKING:  #153 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #153 (line in Coconut source)
                    _coconut_match_set_name_golden = _coconut_sentinel  #153 (line in Coconut source)
                    golden = _coconut_sentinel  #153 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, Right):  #153 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #153 (line in Coconut source)
                        _coconut_match_set_name_golden = _coconut_match_temp_10[0]  #153 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #153 (line in Coconut source)
                if _coconut_case_match_check_1:  #153 (line in Coconut source)
                    golden = _coconut_match_set_name_golden  #153 (line in Coconut source)
                if _coconut_case_match_check_1 is True:  #153 (line in Coconut source)
                    _coconut_case_match_to_2 = await test.compared(golden, new)  #154 (line in Coconut source)
                    _coconut_case_match_check_2 = False  # type: _coconut.bool  #155 (line in Coconut source)
                    if TYPE_CHECKING:  #155 (line in Coconut source)
                        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #155 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_2, Nothing):  #155 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #155 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #155 (line in Coconut source)
                    if _coconut_case_match_check_2 is True:  #155 (line in Coconut source)
                        return deleted_if(True, testPassed(""))  #156 (line in Coconut source)
                    if _coconut_case_match_check_2 is False:  #157 (line in Coconut source)
                        if TYPE_CHECKING:  #157 (line in Coconut source)
                            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #157 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_2, Just):  #157 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #157 (line in Coconut source)
                            if _coconut_match_temp_12 is not None:  #157 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #157 (line in Coconut source)
                        if _coconut_case_match_check_2 and not (lookupOption(AcceptTests, options).accepted):  #157 (line in Coconut source)
                            _coconut_case_match_check_2 = False  #157 (line in Coconut source)
                        if _coconut_case_match_check_2 is True:  #157 (line in Coconut source)
                            if TYPE_CHECKING:  #157 (line in Coconut source)
                                assert lookupOption(AcceptTests, options).accepted  #157 (line in Coconut source)
                            return updated(new, "Accepted the new version")  #158 (line in Coconut source)
                    if _coconut_case_match_check_2 is False:  #159 (line in Coconut source)
                        if TYPE_CHECKING:  #159 (line in Coconut source)
                            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #159 (line in Coconut source)
                            _coconut_match_set_name_reason = _coconut_sentinel  #159 (line in Coconut source)
                            reason = _coconut_sentinel  #159 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_2, Just):  #159 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #159 (line in Coconut source)
                            if _coconut_match_temp_13 is not None:  #159 (line in Coconut source)
                                _coconut_match_set_name_reason = _coconut_match_temp_13[0]  #159 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #159 (line in Coconut source)
                        if _coconut_case_match_check_2:  #159 (line in Coconut source)
                            reason = _coconut_match_set_name_reason  #159 (line in Coconut source)
                        if _coconut_case_match_check_2 is True:  #159 (line in Coconut source)
                            return deleted_if(False, testFailed(reason))  #160 (line in Coconut source)


                    if _coconut_case_match_check_2 is False:  #154 (line in Coconut source)
                        if TYPE_CHECKING:  #154 (line in Coconut source)
                            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #154 (line in Coconut source)
                            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #154 (line in Coconut source)
                                _coconut.match_already_handled()  #154 (line in Coconut source)
                            else:  #154 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_case_match_to_2)  #154 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_case_match_to_2)  #154 (line in Coconut source)

                else:  #142 (line in Coconut source)
                    if TYPE_CHECKING:  #142 (line in Coconut source)
                        _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #142 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #142 (line in Coconut source)
                            _coconut.match_already_handled()  #142 (line in Coconut source)
                        else:  #142 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_1)  #142 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_1)  #142 (line in Coconut source)

        else:  #138 (line in Coconut source)
            if TYPE_CHECKING:  #138 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #138 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #138 (line in Coconut source)
                    _coconut.match_already_handled()  #138 (line in Coconut source)
                else:  #138 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #138 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runGolden)  #125 (line in Coconut source)


__all__ = [  #163 (line in Coconut source)
    "Golden",  #164 (line in Coconut source)
    "AcceptTests",  #165 (line in Coconut source)
    "NoCreateFile",  #166 (line in Coconut source)
    "SizeCutoff",  #167 (line in Coconut source)
    "DeleteOutputFile",  #168 (line in Coconut source)
    "runGolden",  #169 (line in Coconut source)
    "Never",  #170 (line in Coconut source)
    "OnPass",  #171 (line in Coconut source)
    "Always"]  #172 (line in Coconut source)
