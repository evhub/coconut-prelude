#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb1a777d4

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Data/GraphViz/Attributes/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.GraphViz.Attributes.Internal: the places on a node that an edge can go to.
"""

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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.deriving import Bounded  #7 (line in Coconut source)
from prelude.base.deriving import Enum  #7 (line in Coconut source)
from prelude.base.deriving import Ord  #7 (line in Coconut source)
from prelude.base.deriving import Read  #7 (line in Coconut source)
from prelude.base.deriving import constructors_of  #7 (line in Coconut source)
from prelude.base.deriving import deriving  #7 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Nothing  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Data.GraphViz.Internal.Names import named  #9 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import Parse  #10 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import both  #10 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import character  #10 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import ignoreSep  #10 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import optional  #10 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import parse  #10 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import parseEscaped  #10 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import parseUnqt  #10 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import quotedParse  #10 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import quotelessString  #10 (line in Coconut source)
from prelude.Data.GraphViz.Parsing import then  #10 (line in Coconut source)
from prelude.Data.GraphViz.Printing import DotCode  #23 (line in Coconut source)
from prelude.Data.GraphViz.Printing import dquotes  #23 (line in Coconut source)
from prelude.Data.GraphViz.Printing import hcat  #23 (line in Coconut source)
from prelude.Data.GraphViz.Printing import printIt  #23 (line in Coconut source)
from prelude.Data.GraphViz.Printing import text  #23 (line in Coconut source)
from prelude.Data.GraphViz.Printing import toDot  #23 (line in Coconut source)
from prelude.Data.GraphViz.Printing import unqtDot  #23 (line in Coconut source)


@deriving(Ord, Read)  #34 (line in Coconut source)
class PN(_coconut.NamedTuple("PN", [("portName", 'str')])):  #35 (line in Coconut source)
    """
    newtype PortName = PN {portName :: Text}
    -- a name can't have a colon in it
    """  #39 (line in Coconut source)

    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('portName',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        portName: str  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (portName,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)

    @_coconut_tco  #41 (line in Coconut source)
    def __unqtDot__(self) -> DotCode:  #41 (line in Coconut source)
        return _coconut_tail_call_of(unqtDot)(self.portName)  #41 (line in Coconut source)


    @_coconut_tco  #43 (line in Coconut source)
    def __toDot__(self) -> DotCode:  #43 (line in Coconut source)
        return _coconut_tail_call_of(toDot)(self.portName)  #43 (line in Coconut source)


    @staticmethod  #45 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    def __parseUnqt__() -> Parse[PN]:  #46 (line in Coconut source)
        return _coconut_tail_call_of(parseEscaped(False, "", '":').__fmap__)(PN)  #46 (line in Coconut source)


    @staticmethod  #48 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    def __parse__() -> Parse[PN]:  #49 (line in Coconut source)
        return _coconut_tail_call_of(quotedParse(parseUnqt(PN)).onFail)(quotelessString.__fmap__(PN))  #50 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('portName',))  #50 (line in Coconut source)

if TYPE_CHECKING:  #53 (line in Coconut source)
    PortName = _coconut.TypeAliasType("PortName", 'PN')  # type: _coconut.typing.TypeAlias  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    PortName = _coconut_type_alias('PortName', 'PN', _coconut.globals())  #53 (line in Coconut source)



@deriving(Ord, Enum, Bounded, Read)  #56 (line in Coconut source)
@named(  #57 (line in Coconut source)
    North="n",  #58 (line in Coconut source)
    NorthEast="ne",  #59 (line in Coconut source)
    East="e",  #60 (line in Coconut source)
    SouthEast="se",  #61 (line in Coconut source)
    South="s",  #62 (line in Coconut source)
    SouthWest="sw",  #63 (line in Coconut source)
    West="w",  #64 (line in Coconut source)
    NorthWest="nw",  #65 (line in Coconut source)
    CenterPoint="c",  #66 (line in Coconut source)
    NoCP="_")  #67 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Compass'))  #69 (line in Coconut source)
class _coconut_union_Compass(_coconut.union_base):  #69 (line in Coconut source)
    """
    data CompassPoint = North | NorthEast | East | SouthEast | South
                      | SouthWest | West | NorthWest | CenterPoint | NoCP
    -- PortPos has a CompassPoint too, so the type has another name here
    """  #74 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    if TYPE_CHECKING:  #69 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[North], _coconut.typing.Type[NorthEast], _coconut.typing.Type[East], _coconut.typing.Type[SouthEast], _coconut.typing.Type[South], _coconut.typing.Type[SouthWest], _coconut.typing.Type[West], _coconut.typing.Type[NorthWest], _coconut.typing.Type[CenterPoint], _coconut.typing.Type[NoCP]], ...]]'  #69 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Compass]]'  #69 (line in Coconut source)
    else:  #69 (line in Coconut source)
        _coconut_union_variants = ('North', 'NorthEast', 'East', 'SouthEast', 'South', 'SouthWest', 'West', 'NorthWest', 'CenterPoint', 'NoCP')  #69 (line in Coconut source)
class North(_coconut_union_Compass, _coconut.collections.namedtuple("North", ()), _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ()  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)

class NorthEast(_coconut_union_Compass, _coconut.collections.namedtuple("NorthEast", ()), _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ()  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)

class East(_coconut_union_Compass, _coconut.collections.namedtuple("East", ()), _coconut.union_variant):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ()  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)

class SouthEast(_coconut_union_Compass, _coconut.collections.namedtuple("SouthEast", ()), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ()  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)

class South(_coconut_union_Compass, _coconut.collections.namedtuple("South", ()), _coconut.union_variant):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ()  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)

class SouthWest(_coconut_union_Compass, _coconut.collections.namedtuple("SouthWest", ()), _coconut.union_variant):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ()  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)

class West(_coconut_union_Compass, _coconut.collections.namedtuple("West", ()), _coconut.union_variant):  #81 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ()  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)

class NorthWest(_coconut_union_Compass, _coconut.collections.namedtuple("NorthWest", ()), _coconut.union_variant):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ()  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)

class CenterPoint(_coconut_union_Compass, _coconut.collections.namedtuple("CenterPoint", ()), _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ()  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)

class NoCP(_coconut_union_Compass, _coconut.collections.namedtuple("NoCP", ()), _coconut.union_variant):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ()  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)



if TYPE_CHECKING:  #69 (line in Coconut source)
    Compass: _coconut.typing.TypeAlias = North | NorthEast | East | SouthEast | South | SouthWest | West | NorthWest | CenterPoint | NoCP  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    _coconut_union_Compass.__union_variants__ = (North, NorthEast, East, SouthEast, South, SouthWest, West, NorthWest, CenterPoint, NoCP)  #69 (line in Coconut source)
    _coconut_union_Compass.__union__ = _coconut_union_Compass  #69 (line in Coconut source)
    Compass = _coconut_union_Compass  #69 (line in Coconut source)

@deriving(Ord, Read)  #87 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('PortPos'))  #88 (line in Coconut source)
class _coconut_union_PortPos(_coconut.union_base):  #88 (line in Coconut source)
    """
    data PortPos = LabelledPort PortName (Maybe CompassPoint) | CompassPoint CompassPoint
    """  #91 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    if TYPE_CHECKING:  #88 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LabelledPort], _coconut.typing.Type[CompassPoint]], ...]]'  #88 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PortPos]]'  #88 (line in Coconut source)
    else:  #88 (line in Coconut source)
        _coconut_union_variants = ('LabelledPort', 'CompassPoint')  #88 (line in Coconut source)

    if TYPE_CHECKING:  #96 (line in Coconut source)
        @_coconut_tco  #96 (line in Coconut source)
        def __unqtDot__(self: PortPos) -> DotCode:  # pyright: ignore[reportGeneralTypeIssues]  #96 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #96 (line in Coconut source)
                if _coconut.isinstance(self, CompassPoint):  #96 (line in Coconut source)
                    pass  #96 (line in Coconut source)
                elif _coconut.isinstance(self, LabelledPort):  #96 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = self[1]  #96 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #96 (line in Coconut source)
                        pass  #96 (line in Coconut source)
                    else:  #96 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #96 (line in Coconut source)
                else:  #96 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #96 (line in Coconut source)
            _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #100 (line in Coconut source)
            if _coconut.isinstance(self, LabelledPort) and _coconut.isinstance(self.point, Just) and _coconut.bool():  #98 (line in Coconut source)
                _coconut_case_name_0 = self.name  #98 (line in Coconut source)
                _coconut_case_point_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(self.point))[0]  #98 (line in Coconut source)
                return hcat([unqtDot(_coconut_case_name_0), text(":"), unqtDot(_coconut_case_point_0)])  #99 (line in Coconut source)
            _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #100 (line in Coconut source)
            if _coconut.isinstance(self, LabelledPort) and _coconut.is_instance(self.point, _coconut_case_instance_0) and _coconut.bool():  #100 (line in Coconut source)
                _coconut_case_name_1 = self.name  #100 (line in Coconut source)
                return unqtDot(_coconut_case_name_1)  #100 (line in Coconut source)
            if _coconut.isinstance(self, CompassPoint):  #101 (line in Coconut source)
                _coconut_case_point_1 = self.point  #101 (line in Coconut source)
                return unqtDot(_coconut_case_point_1)  #101 (line in Coconut source)

            raise _coconut.NotImplementedError  #96 (line in Coconut source)
    else:  #96 (line in Coconut source)
        @_coconut_tco  #96 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'DotCode'}, classdict=_coconut.locals())  #96 (line in Coconut source)
        def __unqtDot__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #96 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #96 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #96 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #96 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #96 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #96 (line in Coconut source)
            if not _coconut_match_check_0:  #98 (line in Coconut source)
                if not TYPE_CHECKING:  #98 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], LabelledPort)) if _coconut_match_args_len == 1 else False  #98 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #98 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #98 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #98 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_0, LabelledPort)):  #98 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, LabelledPort, 'LabelledPort', 2)  #98 (line in Coconut source)
                            if _coconut_match_temp_1 is not None:  #98 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_1[0]  #98 (line in Coconut source)
                                _coconut_match_temp_2 = _coconut_match_temp_1[1]  #98 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #98 (line in Coconut source)
                                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
                                    if _coconut_match_temp_3 is not None:  #98 (line in Coconut source)
                                        _coconut_match_set_name_point = _coconut_match_temp_3[0]  #98 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                                            _coconut_match_check_0 = True  #98 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #98 (line in Coconut source)
                                        _coconut_match_check_0 = None  #98 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Just, 'Just', 1, ())  #98 (line in Coconut source)
                    if _coconut_match_check_0:  #98 (line in Coconut source)
                        name = _coconut_match_set_name_name  #98 (line in Coconut source)
                        point = _coconut_match_set_name_point  #98 (line in Coconut source)

                        return _coconut_tail_call_of(hcat)([unqtDot(name), text(":"), unqtDot(point)])  #99 (line in Coconut source)

            if not _coconut_match_check_0:  #100 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #100 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[0]  #100 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, LabelledPort)):  #100 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, LabelledPort, 'LabelledPort', 2)  #100 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #100 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_5[0]  #100 (line in Coconut source)
                                _coconut_match_temp_6 = _coconut_match_temp_5[1]  #100 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_6, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #100 (line in Coconut source)
                                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                                    if _coconut_match_temp_7 is not None:  #100 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                                            _coconut_match_check_0 = True  #100 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #100 (line in Coconut source)
                                        _coconut_match_check_0 = None  #100 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Nothing, 'Nothing', 0, ())  #100 (line in Coconut source)
                    if _coconut_match_check_0:  #100 (line in Coconut source)
                        name = _coconut_match_set_name_name  #100 (line in Coconut source)

                        return _coconut_tail_call_of(unqtDot)(name)  #100 (line in Coconut source)

            if not _coconut_match_check_0:  #101 (line in Coconut source)
                if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #101 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, CompassPoint):  #101 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, CompassPoint, 'CompassPoint', 1)  #101 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #101 (line in Coconut source)
                            _coconut_match_set_name_point = _coconut_match_temp_9[0]  #101 (line in Coconut source)
                            if not _coconut_match_kwargs:  #101 (line in Coconut source)
                                _coconut_match_check_0 = True  #101 (line in Coconut source)
                if _coconut_match_check_0:  #101 (line in Coconut source)
                    point = _coconut_match_set_name_point  #101 (line in Coconut source)

                    return _coconut_tail_call_of(unqtDot)(point)  #101 (line in Coconut source)


            if not _coconut_match_check_0:  #96 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __unqtDot__', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #96 (line in Coconut source)




    if TYPE_CHECKING:  #103 (line in Coconut source)
        @_coconut_tco  #103 (line in Coconut source)
        def __toDot__(self: PortPos) -> DotCode:  # pyright: ignore[reportGeneralTypeIssues]  #103 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #103 (line in Coconut source)
                if _coconut.isinstance(self, LabelledPort) or _coconut.isinstance(self, CompassPoint):  #103 (line in Coconut source)
                    pass  #103 (line in Coconut source)
                else:  #103 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #103 (line in Coconut source)
            _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #105 (line in Coconut source)
            _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #105 (line in Coconut source)
            if _coconut.isinstance(self, LabelledPort) and _coconut.is_instance(self.point, _coconut_case_instance_1) and _coconut.bool():  #105 (line in Coconut source)
                name = self.name  #105 (line in Coconut source)
                return toDot(name)  #105 (line in Coconut source)
            if _coconut.isinstance(self, LabelledPort):  #106 (line in Coconut source)
                _coconut_case_self_0 = self  #106 (line in Coconut source)
                return dquotes(unqtDot(_coconut_case_self_0))  #106 (line in Coconut source)
            if _coconut.isinstance(self, CompassPoint):  #107 (line in Coconut source)
                point = self.point  #107 (line in Coconut source)
                return unqtDot(point)  #107 (line in Coconut source)

            raise _coconut.NotImplementedError  #103 (line in Coconut source)
    else:  #103 (line in Coconut source)
        @_coconut_tco  #103 (line in Coconut source)
        @_coconut_match_params('0 self', {"return": 'DotCode'}, classdict=_coconut.locals())  #103 (line in Coconut source)
        def __toDot__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #103 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #103 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #103 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #103 (line in Coconut source)
            if not _coconut_match_check_1:  #105 (line in Coconut source)
                if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #105 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, LabelledPort):  #105 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, LabelledPort, 'LabelledPort', 2)  #105 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #105 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_11[0]  #105 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_temp_11[1]  #105 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_12, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #105 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #105 (line in Coconut source)
                                if _coconut_match_temp_13 is not None:  #105 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #105 (line in Coconut source)
                                        _coconut_match_check_1 = True  #105 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #105 (line in Coconut source)
                                    _coconut_match_check_1 = None  #105 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_12, Nothing, 'Nothing', 0, ())  #105 (line in Coconut source)
                if _coconut_match_check_1:  #105 (line in Coconut source)
                    name = _coconut_match_set_name_name  #105 (line in Coconut source)

                    return _coconut_tail_call_of(toDot)(name)  #105 (line in Coconut source)

            if not _coconut_match_check_1:  #106 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #106 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, LabelledPort):  #106 (line in Coconut source)
                        _coconut_match_set_name_self = _coconut_match_temp_14  #106 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, LabelledPort, 'LabelledPort', 2)  #106 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #106 (line in Coconut source)
                            if not _coconut_match_kwargs:  #106 (line in Coconut source)
                                _coconut_match_check_1 = True  #106 (line in Coconut source)
                if _coconut_match_check_1:  #106 (line in Coconut source)
                    self = _coconut_match_set_name_self  #106 (line in Coconut source)

                    return _coconut_tail_call_of(dquotes)(unqtDot(self))  #106 (line in Coconut source)

            if not _coconut_match_check_1:  #107 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #107 (line in Coconut source)
                if _coconut_match_args_len == 1:  #107 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #107 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, CompassPoint):  #107 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, CompassPoint, 'CompassPoint', 1)  #107 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #107 (line in Coconut source)
                            _coconut_match_set_name_point = _coconut_match_temp_17[0]  #107 (line in Coconut source)
                            if not _coconut_match_kwargs:  #107 (line in Coconut source)
                                _coconut_match_check_1 = True  #107 (line in Coconut source)
                if _coconut_match_check_1:  #107 (line in Coconut source)
                    point = _coconut_match_set_name_point  #107 (line in Coconut source)

                    return _coconut_tail_call_of(unqtDot)(point)  #107 (line in Coconut source)


            if not _coconut_match_check_1:  #103 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toDot__', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #103 (line in Coconut source)




    @staticmethod  #109 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    def __parseUnqt__() -> Parse[PortPos]:  #110 (line in Coconut source)
        return _coconut_tail_call_of(both)(  #111 (line in Coconut source)
            _port_pos,  #112 (line in Coconut source)
            parseUnqt(PN),  #113 (line in Coconut source)
            optional(then(character(":"), parseUnqt(Compass))))  #114 (line in Coconut source)


    @staticmethod  #117 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    def __parse__() -> Parse[PortPos]:  #118 (line in Coconut source)
        return _coconut_tail_call_of(quotedParse(parseUnqt(PortPos)).onFail)(  #119 (line in Coconut source)
            quotelessString.__fmap__(lambda name: _port_pos(PN(name), nothing)))  #120 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #88 (line in Coconut source)
class LabelledPort(_coconut_union_PortPos, _coconut.NamedTuple("LabelledPort", [("name", 'PN'), ("point", 'Maybe[Compass]')]), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('name', 'point')  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        name: PN  #92 (line in Coconut source)
        point: Maybe[Compass]  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, point,) = _coconut.data_field_getters(2)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
    def __new__(cls, name: PN, point: Maybe[Compass]=nothing):  #92 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, point))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #92 (line in Coconut source)
        _field_defaults = {"point": __new__.__defaults__[0]}  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'point'))  #92 (line in Coconut source)
class CompassPoint(_coconut_union_PortPos, _coconut.NamedTuple("CompassPoint", [("point", 'Compass')]), _coconut.union_variant):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ('point',)  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        point: Compass  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (point,) = _coconut.data_field_getters(1)  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('point',))  #93 (line in Coconut source)

if TYPE_CHECKING:  #88 (line in Coconut source)
    PortPos: _coconut.typing.TypeAlias = LabelledPort | CompassPoint  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    _coconut_union_PortPos.__union_variants__ = (LabelledPort, CompassPoint)  #88 (line in Coconut source)
    _coconut_union_PortPos.__union__ = _coconut_union_PortPos  #88 (line in Coconut source)
    PortPos = _coconut_union_PortPos  #88 (line in Coconut source)

@memoize(None)  #124 (line in Coconut source)
@_coconut_tco  #125 (line in Coconut source)
@_coconut_lazy_annotated  #125 (line in Coconut source)
def compassLookup() -> T.Mapping[str, Compass]:  #125 (line in Coconut source)
    """The compass points by the names that they have in Dot code."""  #126 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({printIt(con()): con() for con in constructors_of(Compass)})  #127 (line in Coconut source)



if TYPE_CHECKING:  #130 (line in Coconut source)
    def _port_pos(name: PN, point: Maybe[Compass]) -> PortPos:  #130 (line in Coconut source)
        """A port, unless it has the name of a compass point."""  #130 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #133 (line in Coconut source)
        if _coconut.isinstance(name, PN) and _coconut.is_instance(point, _coconut_case_instance_2):  #133 (line in Coconut source)
            _coconut_case_name_2 = name.portName  #133 (line in Coconut source)
            if _coconut_case_name_2 in compassLookup():  #133 (line in Coconut source)
                return CompassPoint(compassLookup()[_coconut_case_name_2])  #134 (line in Coconut source)
        return LabelledPort(name, point)  #135 (line in Coconut source)


else:  #130 (line in Coconut source)
    @_coconut_match_params('0 name, point', {"name": 'PN', "point": 'Maybe[Compass]', "return": 'PortPos'})  #130 (line in Coconut source)
    def _port_pos(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #130 (line in Coconut source)
        """A port, unless it has the name of a compass point."""  #130 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #130 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #130 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #130 (line in Coconut source)
        if not _coconut_match_check_2:  #133 (line in Coconut source)
            if _coconut_match_args_len == 2:  #133 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #133 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #133 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_18, PN if TYPE_CHECKING or _coconut_type(PN) is _coconut_type else _coconut_checkable(PN))) and (_coconut.isinstance(_coconut_match_temp_19, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))):  #133 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_18, PN, 'PN', 1)  #133 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                    if (_coconut_match_temp_20 is not None) and (_coconut_match_temp_21 is not None):  #133 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_20[0]  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_2 = True  #133 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #133 (line in Coconut source)
                        _coconut_match_check_2 = None  #133 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_19, Nothing, 'Nothing', 0, ())  #133 (line in Coconut source)
            if _coconut_match_check_2:  #133 (line in Coconut source)
                name = _coconut_match_set_name_name  #133 (line in Coconut source)
                if name in compassLookup():  #133 (line in Coconut source)

                    return CompassPoint(compassLookup()[name])  #134 (line in Coconut source)
                else:  #133 (line in Coconut source)
                    _coconut_match_check_2 = False  #133 (line in Coconut source)

        if not _coconut_match_check_2:  #135 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("point" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #135 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("point")  #135 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_22  #135 (line in Coconut source)
                _coconut_match_set_name_point = _coconut_match_temp_23  #135 (line in Coconut source)
                if not _coconut_match_kwargs:  #135 (line in Coconut source)
                    _coconut_match_check_2 = True  #135 (line in Coconut source)
            if _coconut_match_check_2:  #135 (line in Coconut source)
                name = _coconut_match_set_name_name  #135 (line in Coconut source)
                point = _coconut_match_set_name_point  #135 (line in Coconut source)

                return LabelledPort(name, point)  #135 (line in Coconut source)



        if not _coconut_match_check_2:  #130 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _port_pos', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #130 (line in Coconut source)




@_coconut_tco  #138 (line in Coconut source)
def parseEdgeBasedPP() -> Parse[PortPos]:  #138 (line in Coconut source)
    """
    parseEdgeBasedPP :: Parse PortPos
    -- after an edge's node, where a port and a point can each have quotes
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(ignoreSep(  #143 (line in Coconut source)
        lambda name, point: LabelledPort(name, Just(point)),  #144 (line in Coconut source)
        parse(PN),  #145 (line in Coconut source)
        character(":"),  #146 (line in Coconut source)
        parse(Compass)  #147 (line in Coconut source)
        ).onFail)(parse(PortPos))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseEdgeBasedPP)  #138 (line in Coconut source)


__all__ = [  #151 (line in Coconut source)
    "PN",  #152 (line in Coconut source)
    "PortName",  #153 (line in Coconut source)
    "Compass",  #154 (line in Coconut source)
    "CompassPoint",  #155 (line in Coconut source)
    "North",  #156 (line in Coconut source)
    "NorthEast",  #157 (line in Coconut source)
    "East",  #158 (line in Coconut source)
    "SouthEast",  #159 (line in Coconut source)
    "South",  #160 (line in Coconut source)
    "SouthWest",  #161 (line in Coconut source)
    "West",  #162 (line in Coconut source)
    "NorthWest",  #163 (line in Coconut source)
    "CenterPoint",  #164 (line in Coconut source)
    "NoCP",  #165 (line in Coconut source)
    "PortPos",  #166 (line in Coconut source)
    "LabelledPort",  #167 (line in Coconut source)
    "compassLookup",  #168 (line in Coconut source)
    "parseEdgeBasedPP"]  #169 (line in Coconut source)
