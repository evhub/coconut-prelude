#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x288836c3

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Types/PkgconfigVersionRange.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Types.PkgconfigVersionRange: ranges of versions of pkg-config's
packages.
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



from prelude.Data.Char import isDigit  #6 (line in Coconut source)
from prelude.Distribution.CabalSpecVersion import CabalSpecV3_0  #7 (line in Coconut source)
from prelude.Distribution.Parsec import ParsecParser  #8 (line in Coconut source)
from prelude.Distribution.Parsec import askCabalSpecVersion  #8 (line in Coconut source)
from prelude.Distribution.Parsec import bind  #8 (line in Coconut source)
from prelude.Distribution.Parsec import munch1  #8 (line in Coconut source)
from prelude.Distribution.Parsec import parsec  #8 (line in Coconut source)
from prelude.Distribution.Pretty import pretty  #15 (line in Coconut source)
from prelude.Distribution.Pretty import prettyShow  #15 (line in Coconut source)
from prelude.Distribution.Types.PkgconfigVersion import PkgconfigVersion  #16 (line in Coconut source)
from prelude.Distribution.Types.VersionRange import versionRangeParser  #17 (line in Coconut source)
from prelude.Distribution.Version import AnyUpperBound  #18 (line in Coconut source)
from prelude.Distribution.Version import InclusiveBound  #18 (line in Coconut source)
from prelude.Distribution.Version import LowerBound  #18 (line in Coconut source)
from prelude.Distribution.Version import NoUpperBound  #18 (line in Coconut source)
from prelude.Distribution.Version import UpperBound  #18 (line in Coconut source)
from prelude.Distribution.Version import Version  #18 (line in Coconut source)
from prelude.Distribution.Version import VersionInterval  #18 (line in Coconut source)
from prelude.Distribution.Version import VersionRange  #18 (line in Coconut source)
from prelude.Distribution.Version import asVersionIntervals  #18 (line in Coconut source)
from prelude.Distribution.Version import isAnyVersion  #18 (line in Coconut source)
from prelude.Text.Parsec import between  #30 (line in Coconut source)
from prelude.Text.Parsec import char  #30 (line in Coconut source)
from prelude.Text.Parsec import label  #30 (line in Coconut source)
from prelude.Text.Parsec import lazy  #30 (line in Coconut source)
from prelude.Text.Parsec import sepBy1  #30 (line in Coconut source)
from prelude.Text.Parsec import spaces  #30 (line in Coconut source)
from prelude.Text.Parsec import string  #30 (line in Coconut source)
from prelude.Text.Parsec import unexpected  #30 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #40 (line in Coconut source)
from prelude.Text.PrettyPrint import _coconut_op_U3c_U2b_U3e  #40 (line in Coconut source)
from prelude.Text.PrettyPrint import parens  #40 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #40 (line in Coconut source)
from prelude.base.deriving import Ord  #41 (line in Coconut source)
from prelude.base.deriving import Read  #41 (line in Coconut source)
from prelude.base.deriving import deriving  #41 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #42 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #42 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #42 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #42 (line in Coconut source)
from prelude.base.show import show  #43 (line in Coconut source)


@deriving(Ord, Read)  #46 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('PkgconfigVersionRange'))  #47 (line in Coconut source)
class _coconut_union_PkgconfigVersionRange(_coconut.union_base):  #47 (line in Coconut source)
    """
    data PkgconfigVersionRange = PcAnyVersion
        | PcThisVersion PkgconfigVersion | PcLaterVersion PkgconfigVersion
        | PcEarlierVersion PkgconfigVersion | PcOrLaterVersion PkgconfigVersion
        | PcOrEarlierVersion PkgconfigVersion
        | PcUnionVersionRanges PkgconfigVersionRange PkgconfigVersionRange
        | PcIntersectVersionRanges PkgconfigVersionRange PkgconfigVersionRange
        deriving (Eq, Ord, Show, Read)
    """  #56 (line in Coconut source)

    __slots__ = ()  #47 (line in Coconut source)
    if TYPE_CHECKING:  #47 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PcAnyVersion], _coconut.typing.Type[PcThisVersion], _coconut.typing.Type[PcLaterVersion], _coconut.typing.Type[PcEarlierVersion], _coconut.typing.Type[PcOrLaterVersion], _coconut.typing.Type[PcOrEarlierVersion], _coconut.typing.Type[PcUnionVersionRanges], _coconut.typing.Type[PcIntersectVersionRanges]], ...]]'  #47 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PkgconfigVersionRange]]'  #47 (line in Coconut source)
    else:  #47 (line in Coconut source)
        _coconut_union_variants = ('PcAnyVersion', 'PcThisVersion', 'PcLaterVersion', 'PcEarlierVersion', 'PcOrLaterVersion', 'PcOrEarlierVersion', 'PcUnionVersionRanges', 'PcIntersectVersionRanges')  #47 (line in Coconut source)

    @_coconut_tco  #72 (line in Coconut source)
    def __pretty__(self: PkgconfigVersionRange) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #72 (line in Coconut source)
        return _coconut_tail_call_of(_pretty)(self, 0)  #72 (line in Coconut source)


    @staticmethod  #74 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def __parsec__() -> ParsecParser[PkgconfigVersionRange]:  #75 (line in Coconut source)
        return _coconut_tail_call_of((bind))(askCabalSpecVersion,  #76 (line in Coconut source)
            (lambda csv: _ranges  #77 (line in Coconut source)
            if csv >= CabalSpecV3_0()  #78 (line in Coconut source)
            else versionRangeParser(munch1(isDigit).__fmap__(int), csv).__fmap__(  #79 (line in Coconut source)
                versionRangeToPkgconfigVersionRange)))  #80 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #47 (line in Coconut source)
class PcAnyVersion(_coconut_union_PkgconfigVersionRange, _coconut.collections.namedtuple("PcAnyVersion", ()), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ()  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)

class PcThisVersion(_coconut_union_PkgconfigVersionRange, _coconut.NamedTuple("PcThisVersion", [("version", 'PkgconfigVersion')]), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('version',)  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        version: PkgconfigVersion  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version,) = _coconut.data_field_getters(1)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version',))  #59 (line in Coconut source)
class PcLaterVersion(_coconut_union_PkgconfigVersionRange, _coconut.NamedTuple("PcLaterVersion", [("version", 'PkgconfigVersion')]), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('version',)  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        version: PkgconfigVersion  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version,) = _coconut.data_field_getters(1)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version',))  #60 (line in Coconut source)
class PcEarlierVersion(_coconut_union_PkgconfigVersionRange, _coconut.NamedTuple("PcEarlierVersion", [("version", 'PkgconfigVersion')]), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('version',)  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        version: PkgconfigVersion  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version,) = _coconut.data_field_getters(1)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version',))  #61 (line in Coconut source)
class PcOrLaterVersion(_coconut_union_PkgconfigVersionRange, _coconut.NamedTuple("PcOrLaterVersion", [("version", 'PkgconfigVersion')]), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('version',)  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        version: PkgconfigVersion  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version,) = _coconut.data_field_getters(1)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version',))  #62 (line in Coconut source)
class PcOrEarlierVersion(_coconut_union_PkgconfigVersionRange, _coconut.NamedTuple("PcOrEarlierVersion", [("version", 'PkgconfigVersion')]), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('version',)  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        version: PkgconfigVersion  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version,) = _coconut.data_field_getters(1)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version',))  #63 (line in Coconut source)
class PcUnionVersionRanges(_coconut_union_PkgconfigVersionRange, _coconut.NamedTuple("PcUnionVersionRanges", [("left", 'PkgconfigVersionRange'), ("right", 'PkgconfigVersionRange')]), _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('left', 'right')  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        left: PkgconfigVersionRange  #64 (line in Coconut source)
        right: PkgconfigVersionRange  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #64 (line in Coconut source)

class PcIntersectVersionRanges(_coconut_union_PkgconfigVersionRange, _coconut.NamedTuple("PcIntersectVersionRanges", [("left", 'PkgconfigVersionRange'), ("right", 'PkgconfigVersionRange')]), _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('left', 'right')  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        left: PkgconfigVersionRange  #66 (line in Coconut source)
        right: PkgconfigVersionRange  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #66 (line in Coconut source)

if TYPE_CHECKING:  #47 (line in Coconut source)
    PkgconfigVersionRange: _coconut.typing.TypeAlias = PcAnyVersion | PcThisVersion | PcLaterVersion | PcEarlierVersion | PcOrLaterVersion | PcOrEarlierVersion | PcUnionVersionRanges | PcIntersectVersionRanges  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    _coconut_union_PkgconfigVersionRange.__union_variants__ = (PcAnyVersion, PcThisVersion, PcLaterVersion, PcEarlierVersion, PcOrLaterVersion, PcOrEarlierVersion, PcUnionVersionRanges, PcIntersectVersionRanges)  #47 (line in Coconut source)
    _coconut_union_PkgconfigVersionRange.__union__ = _coconut_union_PkgconfigVersionRange  #47 (line in Coconut source)
    PkgconfigVersionRange = _coconut_union_PkgconfigVersionRange  #47 (line in Coconut source)

if TYPE_CHECKING:  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def _pretty(vr: PkgconfigVersionRange, d: int) -> Doc:  #85 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #85 (line in Coconut source)
            if _coconut.isinstance(vr, PcAnyVersion) or _coconut.isinstance(vr, PcThisVersion) or _coconut.isinstance(vr, PcLaterVersion) or _coconut.isinstance(vr, PcEarlierVersion) or _coconut.isinstance(vr, PcOrLaterVersion) or _coconut.isinstance(vr, PcOrEarlierVersion) or _coconut.isinstance(vr, PcUnionVersionRanges) or _coconut.isinstance(vr, PcIntersectVersionRanges):  #85 (line in Coconut source)
                pass  #85 (line in Coconut source)
            else:  #85 (line in Coconut source)
                _coconut.match_must_be_total(vr)  #85 (line in Coconut source)
        if _coconut.isinstance(vr, PcAnyVersion):  #87 (line in Coconut source)
            return text("-any")  #87 (line in Coconut source)
        if _coconut.isinstance(vr, PcThisVersion):  #88 (line in Coconut source)
            _coconut_case_v_0 = vr.version  #88 (line in Coconut source)
            return (_coconut_op_U3c_U3e)(text("=="), pretty(_coconut_case_v_0))  #88 (line in Coconut source)
        if _coconut.isinstance(vr, PcLaterVersion):  #89 (line in Coconut source)
            _coconut_case_v_1 = vr.version  #89 (line in Coconut source)
            return (_coconut_op_U3c_U3e)(text(">"), pretty(_coconut_case_v_1))  #89 (line in Coconut source)
        if _coconut.isinstance(vr, PcEarlierVersion):  #90 (line in Coconut source)
            _coconut_case_v_2 = vr.version  #90 (line in Coconut source)
            return (_coconut_op_U3c_U3e)(text("<"), pretty(_coconut_case_v_2))  #90 (line in Coconut source)
        if _coconut.isinstance(vr, PcOrLaterVersion):  #91 (line in Coconut source)
            _coconut_case_v_3 = vr.version  #91 (line in Coconut source)
            return (_coconut_op_U3c_U3e)(text(">="), pretty(_coconut_case_v_3))  #91 (line in Coconut source)
        if _coconut.isinstance(vr, PcOrEarlierVersion):  #92 (line in Coconut source)
            _coconut_case_v_4 = vr.version  #92 (line in Coconut source)
            return (_coconut_op_U3c_U3e)(text("<="), pretty(_coconut_case_v_4))  #92 (line in Coconut source)
        if _coconut.isinstance(vr, PcUnionVersionRanges):  #93 (line in Coconut source)
            _coconut_case_a_0 = vr.left  #93 (line in Coconut source)
            _coconut_case_b_0 = vr.right  #93 (line in Coconut source)
            _coconut_where_doc_0 = (_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)(_pretty(_coconut_case_a_0, 1), text("||")), _pretty(_coconut_case_b_0, 0))  #94 (line in Coconut source)
            return parens(_coconut_where_doc_0) if d > 0 else _coconut_where_doc_0  #93 (line in Coconut source)

        if _coconut.isinstance(vr, PcIntersectVersionRanges):  #95 (line in Coconut source)
            _coconut_case_a_1 = vr.left  #95 (line in Coconut source)
            _coconut_case_b_1 = vr.right  #95 (line in Coconut source)
            _coconut_where_doc_1 = (_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)(_pretty(_coconut_case_a_1, 2), text("&&")), _pretty(_coconut_case_b_1, 1))  #96 (line in Coconut source)


            #: anyPkgconfigVersion :: PkgconfigVersionRange
            return parens(_coconut_where_doc_1) if d > 1 else _coconut_where_doc_1  #95 (line in Coconut source)

        raise _coconut.NotImplementedError  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    @_coconut_match_params('1 vr, d', {"vr": 'PkgconfigVersionRange', "d": 'int', "return": 'Doc'})  #85 (line in Coconut source)
    def _pretty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #85 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #85 (line in Coconut source)
        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if _coconut_match_args_len == 2:  #87 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, PcAnyVersion):  #87 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, PcAnyVersion, 'PcAnyVersion', 0)  #87 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)

                return _coconut_tail_call_of(text)("-any")  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            if _coconut_match_args_len == 2:  #88 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, PcThisVersion):  #88 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, PcThisVersion, 'PcThisVersion', 1)  #88 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_3[0]  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                v = _coconut_match_set_name_v  #88 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U3c_U3e))(text("=="), pretty(v))  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            if _coconut_match_args_len == 2:  #89 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, PcLaterVersion):  #89 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, PcLaterVersion, 'PcLaterVersion', 1)  #89 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #89 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_5[0]  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                v = _coconut_match_set_name_v  #89 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U3c_U3e))(text(">"), pretty(v))  #89 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            if _coconut_match_args_len == 2:  #90 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, PcEarlierVersion):  #90 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, PcEarlierVersion, 'PcEarlierVersion', 1)  #90 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #90 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_7[0]  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                v = _coconut_match_set_name_v  #90 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U3c_U3e))(text("<"), pretty(v))  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #91 (line in Coconut source)
            if _coconut_match_args_len == 2:  #91 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, PcOrLaterVersion):  #91 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, PcOrLaterVersion, 'PcOrLaterVersion', 1)  #91 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #91 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_9[0]  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)
                v = _coconut_match_set_name_v  #91 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U3c_U3e))(text(">="), pretty(v))  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            if _coconut_match_args_len == 2:  #92 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, PcOrEarlierVersion):  #92 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, PcOrEarlierVersion, 'PcOrEarlierVersion', 1)  #92 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #92 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_11[0]  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)
                v = _coconut_match_set_name_v  #92 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U3c_U3e))(text("<="), pretty(v))  #92 (line in Coconut source)

        if not _coconut_match_check_0:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #93 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, PcUnionVersionRanges):  #93 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_data_fields(_coconut_match_temp_12, PcUnionVersionRanges, 'PcUnionVersionRanges', 2)  #93 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_13  #93 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #93 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_14[0]  #93 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_14[1]  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_0 = True  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)
                a = _coconut_match_set_name_a  #93 (line in Coconut source)
                b = _coconut_match_set_name_b  #93 (line in Coconut source)
                d = _coconut_match_set_name_d  #93 (line in Coconut source)

                _coconut_where_doc_0 = (_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)(_pretty(a, 1), text("||")), _pretty(b, 0))  #94 (line in Coconut source)
                if d > 0:  #93 (line in Coconut source)
                    return _coconut_tail_call_of(parens)(_coconut_where_doc_0)  #93 (line in Coconut source)
                return _coconut_where_doc_0  #93 (line in Coconut source)


        if not _coconut_match_check_0:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #95 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #95 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #95 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, PcIntersectVersionRanges):  #95 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_15, PcIntersectVersionRanges, 'PcIntersectVersionRanges', 2)  #95 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_16  #95 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #95 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_17[0]  #95 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_17[1]  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_0 = True  #95 (line in Coconut source)
            if _coconut_match_check_0:  #95 (line in Coconut source)
                a = _coconut_match_set_name_a  #95 (line in Coconut source)
                b = _coconut_match_set_name_b  #95 (line in Coconut source)
                d = _coconut_match_set_name_d  #95 (line in Coconut source)

                _coconut_where_doc_1 = (_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)(_pretty(a, 2), text("&&")), _pretty(b, 1))  #96 (line in Coconut source)



                if d > 1:  #95 (line in Coconut source)
                    return _coconut_tail_call_of(parens)(_coconut_where_doc_1)  #95 (line in Coconut source)
                return _coconut_where_doc_1  #95 (line in Coconut source)


        if _coconut_match_check_0 is False:  #85 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pretty', _coconut_match_args, _coconut_match_kwargs)  #85 (line in Coconut source)




anyPkgconfigVersion: PkgconfigVersionRange = PcAnyVersion()  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)

_OPERATORS = {  #102 (line in Coconut source)
    "==": PcThisVersion,  #103 (line in Coconut source)
    ">": PcLaterVersion,  #104 (line in Coconut source)
    "<": PcEarlierVersion,  #105 (line in Coconut source)
    ">=": PcOrLaterVersion,  #106 (line in Coconut source)
    "<=": PcOrEarlierVersion}  #107 (line in Coconut source)


if TYPE_CHECKING:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    def _after(op: str) -> ParsecParser[PkgconfigVersionRange]:  #111 (line in Coconut source)

        if op == "-":  #113 (line in Coconut source)
            return ((_coconut_op_U2a_U3e)(string("any"), spaces)).__fmap__(const(anyPkgconfigVersion))  #113 (line in Coconut source)
        if op in _OPERATORS:  #114 (line in Coconut source)
            return ((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(spaces, parsec(PkgconfigVersion).__fmap__(_OPERATORS[op])), spaces))  #115 (line in Coconut source)
        return unexpected(f"Unknown version operator {show(op)}")  #117 (line in Coconut source)


else:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    @_coconut_match_params('0 op', {"op": 'str', "return": 'ParsecParser[PkgconfigVersionRange]'})  #111 (line in Coconut source)
    def _after(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #111 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #111 (line in Coconut source)
        if not _coconut_match_check_1:  #113 (line in Coconut source)
            if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                if _coconut_match_args[0] == "-":  #113 (line in Coconut source)
                    if not _coconut_match_kwargs:  #113 (line in Coconut source)
                        _coconut_match_check_1 = True  #113 (line in Coconut source)
            if _coconut_match_check_1:  #113 (line in Coconut source)

                return _coconut_tail_call_of(((_coconut_op_U2a_U3e)(string("any"), spaces)).__fmap__)(const(anyPkgconfigVersion))  #113 (line in Coconut source)

        if not _coconut_match_check_1:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #114 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_18  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                    _coconut_match_check_1 = True  #114 (line in Coconut source)
            if _coconut_match_check_1:  #114 (line in Coconut source)
                op = _coconut_match_set_name_op  #114 (line in Coconut source)
                if op in _OPERATORS:  #114 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_op_U3c_U2a))((_coconut_op_U2a_U3e)(spaces, parsec(PkgconfigVersion).__fmap__(_OPERATORS[op])), spaces)  #115 (line in Coconut source)
                else:  #114 (line in Coconut source)
                    _coconut_match_check_1 = False  #114 (line in Coconut source)

        if not _coconut_match_check_1:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #117 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #117 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_19  #117 (line in Coconut source)
                if not _coconut_match_kwargs:  #117 (line in Coconut source)
                    _coconut_match_check_1 = True  #117 (line in Coconut source)
            if _coconut_match_check_1:  #117 (line in Coconut source)
                op = _coconut_match_set_name_op  #117 (line in Coconut source)

                return _coconut_tail_call_of(unexpected)(f"Unknown version operator {show(op)}")  #117 (line in Coconut source)



        if _coconut_match_check_1 is False:  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)




_factor: ParsecParser[PkgconfigVersionRange] = ((_coconut_op_U3c_U7c_U3e)(  #120 (line in Coconut source)
    between((_coconut_op_U2a_U3e)(  #121 (line in Coconut source)
        label(char("("), "opening paren"), spaces), (_coconut_op_U2a_U3e)(  #122 (line in Coconut source)
        char(")"), spaces),  #123 (line in Coconut source)
        lazy(lambda: _expr)),  #124 (line in Coconut source)
    ((bind)(label(munch1((_coconut_complex_partial(_coconut_in, {1: "<=>^-"}, 2, ()))), "operator"), _after))))  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #120 (line in Coconut source)

_term: ParsecParser[PkgconfigVersionRange] = (  #129 (line in Coconut source)
    sepBy1(_factor, (_coconut_op_U2a_U3e)(string("&&"), spaces)).__fmap__(  #130 (line in Coconut source)
        lambda xs: reduce(lambda acc, x: PcIntersectVersionRanges(x, acc), reversed(xs))))  #131 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)

_expr: ParsecParser[PkgconfigVersionRange] = (  #135 (line in Coconut source)
    sepBy1(_term, (_coconut_op_U2a_U3e)(string("||"), spaces)).__fmap__(  #136 (line in Coconut source)
        lambda xs: reduce(lambda acc, x: PcUnionVersionRanges(x, acc), reversed(xs))))  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #135 (line in Coconut source)

_ranges = (_coconut_op_U2a_U3e)(spaces, _expr)  #141 (line in Coconut source)


def isAnyPkgconfigVersion(vr: PkgconfigVersionRange) -> bool:  #144 (line in Coconut source)
    """
    isAnyPkgconfigVersion :: PkgconfigVersionRange -> Bool
    """  #147 (line in Coconut source)
    return vr == anyPkgconfigVersion  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAnyPkgconfigVersion)  #144 (line in Coconut source)


if TYPE_CHECKING:  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    def withinPkgconfigVersionRange(v: PkgconfigVersion, vr: PkgconfigVersionRange) -> bool:  #151 (line in Coconut source)
        """
    withinPkgconfigVersionRange :: PkgconfigVersion -> PkgconfigVersionRange -> Bool
    """  #151 (line in Coconut source)


        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #151 (line in Coconut source)
            if _coconut.isinstance(vr, PcAnyVersion) or _coconut.isinstance(vr, PcThisVersion) or _coconut.isinstance(vr, PcLaterVersion) or _coconut.isinstance(vr, PcEarlierVersion) or _coconut.isinstance(vr, PcOrLaterVersion) or _coconut.isinstance(vr, PcOrEarlierVersion) or _coconut.isinstance(vr, PcUnionVersionRanges) or _coconut.isinstance(vr, PcIntersectVersionRanges):  #151 (line in Coconut source)
                pass  #151 (line in Coconut source)
            else:  #151 (line in Coconut source)
                _coconut.match_must_be_total(vr)  #151 (line in Coconut source)
        if _coconut.isinstance(vr, PcAnyVersion):  #158 (line in Coconut source)
            return True  #158 (line in Coconut source)
        if _coconut.isinstance(vr, PcThisVersion):  #159 (line in Coconut source)
            _coconut_case_u_0 = vr.version  #159 (line in Coconut source)
            return v == _coconut_case_u_0  #159 (line in Coconut source)
        if _coconut.isinstance(vr, PcLaterVersion):  #160 (line in Coconut source)
            _coconut_case_u_1 = vr.version  #160 (line in Coconut source)
            return v > _coconut_case_u_1  #160 (line in Coconut source)
        if _coconut.isinstance(vr, PcEarlierVersion):  #161 (line in Coconut source)
            _coconut_case_u_2 = vr.version  #161 (line in Coconut source)
            return v < _coconut_case_u_2  #161 (line in Coconut source)
        if _coconut.isinstance(vr, PcOrLaterVersion):  #162 (line in Coconut source)
            _coconut_case_u_3 = vr.version  #162 (line in Coconut source)
            return v >= _coconut_case_u_3  #162 (line in Coconut source)
        if _coconut.isinstance(vr, PcOrEarlierVersion):  #163 (line in Coconut source)
            _coconut_case_u_4 = vr.version  #163 (line in Coconut source)
            return v <= _coconut_case_u_4  #163 (line in Coconut source)
        if _coconut.isinstance(vr, PcUnionVersionRanges):  #164 (line in Coconut source)
            _coconut_case_a_2 = vr.left  #165 (line in Coconut source)
            _coconut_case_b_2 = vr.right  #165 (line in Coconut source)
            return (withinPkgconfigVersionRange(v, _coconut_case_a_2) or withinPkgconfigVersionRange(v, _coconut_case_b_2))  #165 (line in Coconut source)
        if _coconut.isinstance(vr, PcIntersectVersionRanges):  #167 (line in Coconut source)
            _coconut_case_a_3 = vr.left  #168 (line in Coconut source)
            _coconut_case_b_3 = vr.right  #168 (line in Coconut source)
            return (withinPkgconfigVersionRange(v, _coconut_case_a_3) and withinPkgconfigVersionRange(v, _coconut_case_b_3))  #168 (line in Coconut source)


        raise _coconut.NotImplementedError  #151 (line in Coconut source)
else:  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    @_coconut_match_params('2 v, vr', {"v": 'PkgconfigVersion', "vr": 'PkgconfigVersionRange', "return": 'bool'})  #151 (line in Coconut source)
    def withinPkgconfigVersionRange(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #151 (line in Coconut source)
        """
    withinPkgconfigVersionRange :: PkgconfigVersion -> PkgconfigVersionRange -> Bool
    """  #151 (line in Coconut source)
        while True:  #151 (line in Coconut source)


            _coconut_match_check_2 = False  # type: _coconut.bool  #151 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #151 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #151 (line in Coconut source)
            if not _coconut_match_check_2:  #158 (line in Coconut source)
                if _coconut_match_args_len == 2:  #158 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1]  #158 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, PcAnyVersion):  #158 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_20, PcAnyVersion, 'PcAnyVersion', 0)  #158 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #158 (line in Coconut source)
                            if not _coconut_match_kwargs:  #158 (line in Coconut source)
                                _coconut_match_check_2 = True  #158 (line in Coconut source)
                if _coconut_match_check_2:  #158 (line in Coconut source)

                    return True  #158 (line in Coconut source)

            if not _coconut_match_check_2:  #159 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("v" not in _coconut_match_kwargs):  #159 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_args[0]  #159 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1]  #159 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, PcThisVersion):  #159 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_22, PcThisVersion, 'PcThisVersion', 1)  #159 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #159 (line in Coconut source)
                            _coconut_match_set_name_u = _coconut_match_temp_23[0]  #159 (line in Coconut source)
                            if not _coconut_match_kwargs:  #159 (line in Coconut source)
                                _coconut_match_check_2 = True  #159 (line in Coconut source)
                if _coconut_match_check_2:  #159 (line in Coconut source)
                    v = _coconut_match_set_name_v  #159 (line in Coconut source)
                    u = _coconut_match_set_name_u  #159 (line in Coconut source)

                    return v == u  #159 (line in Coconut source)

            if not _coconut_match_check_2:  #160 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("v" not in _coconut_match_kwargs):  #160 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_args[0]  #160 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1]  #160 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, PcLaterVersion):  #160 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_match_temp_24, PcLaterVersion, 'PcLaterVersion', 1)  #160 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #160 (line in Coconut source)
                            _coconut_match_set_name_u = _coconut_match_temp_25[0]  #160 (line in Coconut source)
                            if not _coconut_match_kwargs:  #160 (line in Coconut source)
                                _coconut_match_check_2 = True  #160 (line in Coconut source)
                if _coconut_match_check_2:  #160 (line in Coconut source)
                    v = _coconut_match_set_name_v  #160 (line in Coconut source)
                    u = _coconut_match_set_name_u  #160 (line in Coconut source)

                    return v > u  #160 (line in Coconut source)

            if not _coconut_match_check_2:  #161 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("v" not in _coconut_match_kwargs):  #161 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_args[0]  #161 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1]  #161 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, PcEarlierVersion):  #161 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_match_temp_26, PcEarlierVersion, 'PcEarlierVersion', 1)  #161 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #161 (line in Coconut source)
                            _coconut_match_set_name_u = _coconut_match_temp_27[0]  #161 (line in Coconut source)
                            if not _coconut_match_kwargs:  #161 (line in Coconut source)
                                _coconut_match_check_2 = True  #161 (line in Coconut source)
                if _coconut_match_check_2:  #161 (line in Coconut source)
                    v = _coconut_match_set_name_v  #161 (line in Coconut source)
                    u = _coconut_match_set_name_u  #161 (line in Coconut source)

                    return v < u  #161 (line in Coconut source)

            if not _coconut_match_check_2:  #162 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("v" not in _coconut_match_kwargs):  #162 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_args[0]  #162 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1]  #162 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_28, PcOrLaterVersion):  #162 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_data_fields(_coconut_match_temp_28, PcOrLaterVersion, 'PcOrLaterVersion', 1)  #162 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #162 (line in Coconut source)
                            _coconut_match_set_name_u = _coconut_match_temp_29[0]  #162 (line in Coconut source)
                            if not _coconut_match_kwargs:  #162 (line in Coconut source)
                                _coconut_match_check_2 = True  #162 (line in Coconut source)
                if _coconut_match_check_2:  #162 (line in Coconut source)
                    v = _coconut_match_set_name_v  #162 (line in Coconut source)
                    u = _coconut_match_set_name_u  #162 (line in Coconut source)

                    return v >= u  #162 (line in Coconut source)

            if not _coconut_match_check_2:  #163 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("v" not in _coconut_match_kwargs):  #163 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_args[0]  #163 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1]  #163 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, PcOrEarlierVersion):  #163 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_match_temp_30, PcOrEarlierVersion, 'PcOrEarlierVersion', 1)  #163 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #163 (line in Coconut source)
                            _coconut_match_set_name_u = _coconut_match_temp_31[0]  #163 (line in Coconut source)
                            if not _coconut_match_kwargs:  #163 (line in Coconut source)
                                _coconut_match_check_2 = True  #163 (line in Coconut source)
                if _coconut_match_check_2:  #163 (line in Coconut source)
                    v = _coconut_match_set_name_v  #163 (line in Coconut source)
                    u = _coconut_match_set_name_u  #163 (line in Coconut source)

                    return v <= u  #163 (line in Coconut source)

            if not _coconut_match_check_2:  #164 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("v" not in _coconut_match_kwargs):  #164 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_args[0]  #164 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[1]  #164 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_32, PcUnionVersionRanges):  #164 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_match_temp_32, PcUnionVersionRanges, 'PcUnionVersionRanges', 2)  #164 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #164 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_33[0]  #164 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_33[1]  #164 (line in Coconut source)
                            if not _coconut_match_kwargs:  #164 (line in Coconut source)
                                _coconut_match_check_2 = True  #164 (line in Coconut source)
                if _coconut_match_check_2:  #164 (line in Coconut source)
                    v = _coconut_match_set_name_v  #164 (line in Coconut source)
                    a = _coconut_match_set_name_a  #164 (line in Coconut source)
                    b = _coconut_match_set_name_b  #164 (line in Coconut source)

                    if TYPE_CHECKING:  #164 (line in Coconut source)
                        return (withinPkgconfigVersionRange(v, a) or withinPkgconfigVersionRange(v, b))  #165 (line in Coconut source)
                    else:  #165 (line in Coconut source)
                        _coconut_tail_operand_0 = withinPkgconfigVersionRange(v, a)  #165 (line in Coconut source)
                        if _coconut_tail_operand_0:  #165 (line in Coconut source)
                            return _coconut_tail_operand_0  #165 (line in Coconut source)
                        try:  #165 (line in Coconut source)
                            _coconut_tre_check_0 = withinPkgconfigVersionRange is _coconut_recursive_func_0  #165 (line in Coconut source)
                        except _coconut.NameError:  #165 (line in Coconut source)
                            _coconut_tre_check_0 = False  #165 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #165 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (v, b,), {}  #164 (line in Coconut source)
                            continue  #164 (line in Coconut source)
                        else:  #165 (line in Coconut source)
                            return _coconut_tail_call_of(withinPkgconfigVersionRange)(v, b)  #165 (line in Coconut source)


            if not _coconut_match_check_2:  #167 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("v" not in _coconut_match_kwargs):  #167 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_args[0]  #167 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[1]  #167 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_34, PcIntersectVersionRanges):  #167 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_data_fields(_coconut_match_temp_34, PcIntersectVersionRanges, 'PcIntersectVersionRanges', 2)  #167 (line in Coconut source)
                        if _coconut_match_temp_35 is not None:  #167 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_35[0]  #167 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_35[1]  #167 (line in Coconut source)
                            if not _coconut_match_kwargs:  #167 (line in Coconut source)
                                _coconut_match_check_2 = True  #167 (line in Coconut source)
                if _coconut_match_check_2:  #167 (line in Coconut source)
                    v = _coconut_match_set_name_v  #167 (line in Coconut source)
                    a = _coconut_match_set_name_a  #167 (line in Coconut source)
                    b = _coconut_match_set_name_b  #167 (line in Coconut source)

                    if TYPE_CHECKING:  #167 (line in Coconut source)
                        return (withinPkgconfigVersionRange(v, a) and withinPkgconfigVersionRange(v, b))  #168 (line in Coconut source)
                    else:  #168 (line in Coconut source)
                        _coconut_tail_operand_0 = withinPkgconfigVersionRange(v, a)  #168 (line in Coconut source)
                        if not _coconut_tail_operand_0:  #168 (line in Coconut source)
                            return _coconut_tail_operand_0  #168 (line in Coconut source)
                        try:  #168 (line in Coconut source)
                            _coconut_tre_check_0 = withinPkgconfigVersionRange is _coconut_recursive_func_0  #168 (line in Coconut source)
                        except _coconut.NameError:  #168 (line in Coconut source)
                            _coconut_tre_check_0 = False  #168 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #168 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (v, b,), {}  #167 (line in Coconut source)
                            continue  #167 (line in Coconut source)
                        else:  #168 (line in Coconut source)
                            return _coconut_tail_call_of(withinPkgconfigVersionRange)(v, b)  #168 (line in Coconut source)




            if _coconut_match_check_2 is False:  #151 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def withinPkgconfigVersionRange', _coconut_match_args, _coconut_match_kwargs)  #151 (line in Coconut source)
            return None  #151 (line in Coconut source)

    _coconut_recursive_func_0 = withinPkgconfigVersionRange  #151 (line in Coconut source)



@_coconut_tco  #172 (line in Coconut source)
def versionToPkgconfigVersion(version: Version) -> PkgconfigVersion:  #172 (line in Coconut source)
    """
    versionToPkgconfigVersion :: Version -> PkgconfigVersion
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(PkgconfigVersion)(prettyShow(version))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(versionToPkgconfigVersion)  #172 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def _lower(bound: LowerBound) -> PkgconfigVersionRange:  #179 (line in Coconut source)
    return _coconut_tail_call_of((PcOrLaterVersion if bound.bound == InclusiveBound() else PcLaterVersion))(  #180 (line in Coconut source)
        versionToPkgconfigVersion(bound.version))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lower)  #179 (line in Coconut source)


if TYPE_CHECKING:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def _interval(lower: LowerBound, upper: AnyUpperBound) -> PkgconfigVersionRange:  #185 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #185 (line in Coconut source)
            if _coconut.isinstance(upper, _coconut.unhandled_data_type(NoUpperBound, 0)[0] or NoUpperBound) or _coconut.isinstance(upper, _coconut.unhandled_data_type(UpperBound, 2)[0] or UpperBound):  #185 (line in Coconut source)
                pass  #185 (line in Coconut source)
            else:  #185 (line in Coconut source)
                _coconut.match_must_be_total(upper)  #185 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, NoUpperBound, 'NoUpperBound', 0)  # type: _coconut_matched_fields  #187 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, UpperBound, 'UpperBound', 2)  # type: _coconut_matched_fields  #188 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(NoUpperBound, _coconut.typing.cast(NoUpperBound, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #187 (line in Coconut source)
        if _coconut.is_instance(upper, _coconut_case_instance_0):  #187 (line in Coconut source)
            return _lower(lower)  #187 (line in Coconut source)
        if _coconut.isinstance(upper, UpperBound):  #188 (line in Coconut source)
            v = _coconut.data_fields_tuple(_coconut.fields_of(UpperBound)(upper))[0]  #188 (line in Coconut source)
            bound = _coconut.data_fields_tuple(_coconut.fields_of(UpperBound)(upper))[1]  #188 (line in Coconut source)
            return PcIntersectVersionRanges(  #188 (line in Coconut source)
                _lower(lower),  #189 (line in Coconut source)
                (PcOrEarlierVersion if bound == InclusiveBound() else PcEarlierVersion)(  #190 (line in Coconut source)
                    versionToPkgconfigVersion(v)))  #191 (line in Coconut source)


        raise _coconut.NotImplementedError  #185 (line in Coconut source)
else:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    @_coconut_match_params('2 lower, upper', {"lower": 'LowerBound', "upper": 'AnyUpperBound', "return": 'PkgconfigVersionRange'})  #185 (line in Coconut source)
    def _interval(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #185 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #185 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
        if not _coconut_match_check_3:  #187 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("lower" not in _coconut_match_kwargs):  #187 (line in Coconut source)
                _coconut_match_set_name_lower = _coconut_match_args[0]  #187 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1]  #187 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, NoUpperBound if TYPE_CHECKING or _coconut_type(NoUpperBound) is _coconut_type else _coconut_checkable(NoUpperBound)):  #187 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, NoUpperBound, 'NoUpperBound', 0)  # type: _coconut_matched_fields  #187 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #187 (line in Coconut source)
                        if not _coconut_match_kwargs:  #187 (line in Coconut source)
                            _coconut_match_check_3 = True  #187 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #187 (line in Coconut source)
                        _coconut_match_check_3 = None  #187 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_36, NoUpperBound, 'NoUpperBound', 0, ())  #187 (line in Coconut source)
            if _coconut_match_check_3:  #187 (line in Coconut source)
                lower = _coconut_match_set_name_lower  #187 (line in Coconut source)

                return _coconut_tail_call_of(_lower)(lower)  #187 (line in Coconut source)

        if not _coconut_match_check_3:  #188 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("lower" not in _coconut_match_kwargs):  #188 (line in Coconut source)
                _coconut_match_set_name_lower = _coconut_match_args[0]  #188 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1]  #188 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, UpperBound if TYPE_CHECKING or _coconut_type(UpperBound) is _coconut_type else _coconut_checkable(UpperBound)):  #188 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, UpperBound, 'UpperBound', 2)  # type: _coconut_matched_fields  #188 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #188 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_39[0]  #188 (line in Coconut source)
                        _coconut_match_set_name_bound = _coconut_match_temp_39[1]  #188 (line in Coconut source)
                        if not _coconut_match_kwargs:  #188 (line in Coconut source)
                            _coconut_match_check_3 = True  #188 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #188 (line in Coconut source)
                        _coconut_match_check_3 = None  #188 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_38, UpperBound, 'UpperBound', 2, ())  #188 (line in Coconut source)
            if _coconut_match_check_3:  #188 (line in Coconut source)
                lower = _coconut_match_set_name_lower  #188 (line in Coconut source)
                v = _coconut_match_set_name_v  #188 (line in Coconut source)
                bound = _coconut_match_set_name_bound  #188 (line in Coconut source)

                return PcIntersectVersionRanges(  #188 (line in Coconut source)
                    _lower(lower),  #189 (line in Coconut source)
                    (PcOrEarlierVersion if bound == InclusiveBound() else PcEarlierVersion)(  #190 (line in Coconut source)
                        versionToPkgconfigVersion(v)))  #191 (line in Coconut source)



        if not _coconut_match_check_3:  #185 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _interval', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_0)  #185 (line in Coconut source)




if TYPE_CHECKING:  #196 (line in Coconut source)
    def _from_intervals(intervals: _coconut.typing.Sequence[VersionInterval]) -> PkgconfigVersionRange:  #196 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((intervals,)))  #198 (line in Coconut source)
        if _coconut.isinstance(intervals, _coconut.abc.Sequence) and not _coconut.isinstance(intervals, (_coconut.str, _coconut.bytes)) and _coconut.len(intervals) == 0:  #198 (line in Coconut source)
            return PcEarlierVersion(PkgconfigVersion("0"))  #198 (line in Coconut source)
        return reduce(PcUnionVersionRanges, starmap(_interval, intervals))  #199 (line in Coconut source)


else:  #196 (line in Coconut source)
    @_coconut_match_params('0 intervals', {"intervals": '_coconut.typing.Sequence[VersionInterval]', "return": 'PkgconfigVersionRange'})  #196 (line in Coconut source)
    def _from_intervals(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #196 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #196 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #196 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #196 (line in Coconut source)
        if not _coconut_match_check_4:  #198 (line in Coconut source)
            if _coconut_match_args_len == 1:  #198 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #198 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_40, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_40) == 0):  #198 (line in Coconut source)
                    if not _coconut_match_kwargs:  #198 (line in Coconut source)
                        _coconut_match_check_4 = True  #198 (line in Coconut source)
            if _coconut_match_check_4:  #198 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #198 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #198 (line in Coconut source)

                return PcEarlierVersion(PkgconfigVersion("0"))  #198 (line in Coconut source)

        if not _coconut_match_check_4:  #199 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("intervals" in _coconut_match_kwargs)):  #199 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("intervals")  #199 (line in Coconut source)
                _coconut_match_set_name_intervals = _coconut_match_temp_41  #199 (line in Coconut source)
                if not _coconut_match_kwargs:  #199 (line in Coconut source)
                    _coconut_match_check_4 = True  #199 (line in Coconut source)
            if _coconut_match_check_4:  #199 (line in Coconut source)
                intervals = _coconut_match_set_name_intervals  #199 (line in Coconut source)

                return reduce(PcUnionVersionRanges, starmap(_interval, intervals))  #199 (line in Coconut source)



        if _coconut_match_check_4 is False:  #196 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_intervals', _coconut_match_args, _coconut_match_kwargs)  #196 (line in Coconut source)




@_coconut_tco  #202 (line in Coconut source)
def versionRangeToPkgconfigVersionRange(vr: VersionRange) -> PkgconfigVersionRange:  #202 (line in Coconut source)
    """
    versionRangeToPkgconfigVersionRange :: VersionRange -> PkgconfigVersionRange
    """  #205 (line in Coconut source)
    if isAnyVersion(vr):  #206 (line in Coconut source)
        return PcAnyVersion()  #206 (line in Coconut source)
    return _coconut_tail_call_of(_from_intervals)(asVersionIntervals(vr))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(versionRangeToPkgconfigVersionRange)  #202 (line in Coconut source)


__all__ = [  #209 (line in Coconut source)
    "anyPkgconfigVersion",  #210 (line in Coconut source)
    "isAnyPkgconfigVersion",  #211 (line in Coconut source)
    "PcAnyVersion",  #212 (line in Coconut source)
    "PcEarlierVersion",  #213 (line in Coconut source)
    "PcIntersectVersionRanges",  #214 (line in Coconut source)
    "PcLaterVersion",  #215 (line in Coconut source)
    "PcOrEarlierVersion",  #216 (line in Coconut source)
    "PcOrLaterVersion",  #217 (line in Coconut source)
    "PcThisVersion",  #218 (line in Coconut source)
    "PcUnionVersionRanges",  #219 (line in Coconut source)
    "PkgconfigVersionRange",  #220 (line in Coconut source)
    "versionRangeToPkgconfigVersionRange",  #221 (line in Coconut source)
    "versionToPkgconfigVersion",  #222 (line in Coconut source)
    "withinPkgconfigVersionRange"]  #223 (line in Coconut source)
