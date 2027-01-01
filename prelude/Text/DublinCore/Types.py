#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x88a47124

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Text/DublinCore/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.DublinCore.Types (the feed package): the Dublin Core elements, which describe a
resource, and that RSS 1.0 uses.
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



from prelude.base.deriving import deriving  #6 (line in Coconut source)
from prelude.base.deriving import Ord  #6 (line in Coconut source)
from prelude.base.deriving import Read  #6 (line in Coconut source)


@deriving(Ord, Read)  #9 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('DCInfo'))  #10 (line in Coconut source)
class _coconut_union_DCInfo(_coconut.union_base):  #10 (line in Coconut source)
    """
    data DCInfo = DC_Title | DC_Creator | ... | DC_Rights | DC_Other Text
    """  #13 (line in Coconut source)
    __slots__ = ()  #10 (line in Coconut source)
    if TYPE_CHECKING:  #10 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DC_Title], _coconut.typing.Type[DC_Creator], _coconut.typing.Type[DC_Subject], _coconut.typing.Type[DC_Description], _coconut.typing.Type[DC_Publisher], _coconut.typing.Type[DC_Contributor], _coconut.typing.Type[DC_Date], _coconut.typing.Type[DC_Type], _coconut.typing.Type[DC_Format], _coconut.typing.Type[DC_Identifier], _coconut.typing.Type[DC_Source], _coconut.typing.Type[DC_Language], _coconut.typing.Type[DC_Relation], _coconut.typing.Type[DC_Coverage], _coconut.typing.Type[DC_Rights], _coconut.typing.Type[DC_Other]], ...]]'  #10 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DCInfo]]'  #10 (line in Coconut source)
    else:  #10 (line in Coconut source)
        _coconut_union_variants = ('DC_Title', 'DC_Creator', 'DC_Subject', 'DC_Description', 'DC_Publisher', 'DC_Contributor', 'DC_Date', 'DC_Type', 'DC_Format', 'DC_Identifier', 'DC_Source', 'DC_Language', 'DC_Relation', 'DC_Coverage', 'DC_Rights', 'DC_Other')  #10 (line in Coconut source)
class DC_Title(_coconut_union_DCInfo, _coconut.collections.namedtuple("DC_Title", ()), _coconut.union_variant):  # a name given to the resource  #14 (line in Coconut source)
    __slots__ = ()  # a name given to the resource  #14 (line in Coconut source)
    _coconut_is_data = True  # a name given to the resource  #14 (line in Coconut source)
    __match_args__ = ()  # a name given to the resource  #14 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # a name given to the resource  #14 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # a name given to the resource  #14 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # a name given to the resource  #14 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # a name given to the resource  #14 (line in Coconut source)
    def __eq__(self, other):  # a name given to the resource  #14 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # a name given to the resource  #14 (line in Coconut source)
    def __hash__(self):  # a name given to the resource  #14 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # a name given to the resource  #14 (line in Coconut source)
    if not TYPE_CHECKING:  # a name given to the resource  #14 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # a name given to the resource  #14 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # a name given to the resource  #14 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # a name given to the resource  #14 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # a name given to the resource  #14 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # a name given to the resource  #14 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # a name given to the resource  #14 (line in Coconut source)

class DC_Creator(_coconut_union_DCInfo, _coconut.collections.namedtuple("DC_Creator", ()), _coconut.union_variant):  # who's primarily responsible for making its content  #15 (line in Coconut source)
    __slots__ = ()  # who's primarily responsible for making its content  #15 (line in Coconut source)
    _coconut_is_data = True  # who's primarily responsible for making its content  #15 (line in Coconut source)
    __match_args__ = ()  # who's primarily responsible for making its content  #15 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # who's primarily responsible for making its content  #15 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # who's primarily responsible for making its content  #15 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # who's primarily responsible for making its content  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # who's primarily responsible for making its content  #15 (line in Coconut source)
    def __eq__(self, other):  # who's primarily responsible for making its content  #15 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # who's primarily responsible for making its content  #15 (line in Coconut source)
    def __hash__(self):  # who's primarily responsible for making its content  #15 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # who's primarily responsible for making its content  #15 (line in Coconut source)
    if not TYPE_CHECKING:  # who's primarily responsible for making its content  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # who's primarily responsible for making its content  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # who's primarily responsible for making its content  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # who's primarily responsible for making its content  #15 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # who's primarily responsible for making its content  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # who's primarily responsible for making its content  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # who's primarily responsible for making its content  #15 (line in Coconut source)

class DC_Subject(_coconut_union_DCInfo, _coconut.collections.namedtuple("DC_Subject", ()), _coconut.union_variant):  # the topic of its content  #16 (line in Coconut source)
    __slots__ = ()  # the topic of its content  #16 (line in Coconut source)
    _coconut_is_data = True  # the topic of its content  #16 (line in Coconut source)
    __match_args__ = ()  # the topic of its content  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # the topic of its content  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # the topic of its content  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # the topic of its content  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # the topic of its content  #16 (line in Coconut source)
    def __eq__(self, other):  # the topic of its content  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # the topic of its content  #16 (line in Coconut source)
    def __hash__(self):  # the topic of its content  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # the topic of its content  #16 (line in Coconut source)
    if not TYPE_CHECKING:  # the topic of its content  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # the topic of its content  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # the topic of its content  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # the topic of its content  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # the topic of its content  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # the topic of its content  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # the topic of its content  #16 (line in Coconut source)

class DC_Description(_coconut_union_DCInfo, _coconut.collections.namedtuple("DC_Description", ()), _coconut.union_variant):  # an account of its content  #17 (line in Coconut source)
    __slots__ = ()  # an account of its content  #17 (line in Coconut source)
    _coconut_is_data = True  # an account of its content  #17 (line in Coconut source)
    __match_args__ = ()  # an account of its content  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # an account of its content  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # an account of its content  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # an account of its content  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # an account of its content  #17 (line in Coconut source)
    def __eq__(self, other):  # an account of its content  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # an account of its content  #17 (line in Coconut source)
    def __hash__(self):  # an account of its content  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # an account of its content  #17 (line in Coconut source)
    if not TYPE_CHECKING:  # an account of its content  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # an account of its content  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # an account of its content  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # an account of its content  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # an account of its content  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # an account of its content  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # an account of its content  #17 (line in Coconut source)

class DC_Publisher(_coconut_union_DCInfo, _coconut.collections.namedtuple("DC_Publisher", ()), _coconut.union_variant):  # who's responsible for making it available  #18 (line in Coconut source)
    __slots__ = ()  # who's responsible for making it available  #18 (line in Coconut source)
    _coconut_is_data = True  # who's responsible for making it available  #18 (line in Coconut source)
    __match_args__ = ()  # who's responsible for making it available  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # who's responsible for making it available  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # who's responsible for making it available  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # who's responsible for making it available  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # who's responsible for making it available  #18 (line in Coconut source)
    def __eq__(self, other):  # who's responsible for making it available  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # who's responsible for making it available  #18 (line in Coconut source)
    def __hash__(self):  # who's responsible for making it available  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # who's responsible for making it available  #18 (line in Coconut source)
    if not TYPE_CHECKING:  # who's responsible for making it available  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # who's responsible for making it available  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # who's responsible for making it available  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # who's responsible for making it available  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # who's responsible for making it available  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # who's responsible for making it available  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # who's responsible for making it available  #18 (line in Coconut source)

class DC_Contributor(_coconut_union_DCInfo, _coconut.collections.namedtuple("DC_Contributor", ()), _coconut.union_variant):  # who's responsible for contributions to its content  #19 (line in Coconut source)
    __slots__ = ()  # who's responsible for contributions to its content  #19 (line in Coconut source)
    _coconut_is_data = True  # who's responsible for contributions to its content  #19 (line in Coconut source)
    __match_args__ = ()  # who's responsible for contributions to its content  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # who's responsible for contributions to its content  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # who's responsible for contributions to its content  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # who's responsible for contributions to its content  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # who's responsible for contributions to its content  #19 (line in Coconut source)
    def __eq__(self, other):  # who's responsible for contributions to its content  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # who's responsible for contributions to its content  #19 (line in Coconut source)
    def __hash__(self):  # who's responsible for contributions to its content  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # who's responsible for contributions to its content  #19 (line in Coconut source)
    if not TYPE_CHECKING:  # who's responsible for contributions to its content  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # who's responsible for contributions to its content  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # who's responsible for contributions to its content  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # who's responsible for contributions to its content  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # who's responsible for contributions to its content  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # who's responsible for contributions to its content  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # who's responsible for contributions to its content  #19 (line in Coconut source)

class DC_Date(_coconut_union_DCInfo, _coconut.collections.namedtuple("DC_Date", ()), _coconut.union_variant):  # a date in its life cycle, as YYYY-MM-DD  #20 (line in Coconut source)
    __slots__ = ()  # a date in its life cycle, as YYYY-MM-DD  #20 (line in Coconut source)
    _coconut_is_data = True  # a date in its life cycle, as YYYY-MM-DD  #20 (line in Coconut source)
    __match_args__ = ()  # a date in its life cycle, as YYYY-MM-DD  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # a date in its life cycle, as YYYY-MM-DD  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # a date in its life cycle, as YYYY-MM-DD  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # a date in its life cycle, as YYYY-MM-DD  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # a date in its life cycle, as YYYY-MM-DD  #20 (line in Coconut source)
    def __eq__(self, other):  # a date in its life cycle, as YYYY-MM-DD  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # a date in its life cycle, as YYYY-MM-DD  #20 (line in Coconut source)
    def __hash__(self):  # a date in its life cycle, as YYYY-MM-DD  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # a date in its life cycle, as YYYY-MM-DD  #20 (line in Coconut source)
    if not TYPE_CHECKING:  # a date in its life cycle, as YYYY-MM-DD  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # a date in its life cycle, as YYYY-MM-DD  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # a date in its life cycle, as YYYY-MM-DD  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # a date in its life cycle, as YYYY-MM-DD  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # a date in its life cycle, as YYYY-MM-DD  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # a date in its life cycle, as YYYY-MM-DD  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # a date in its life cycle, as YYYY-MM-DD  #20 (line in Coconut source)

class DC_Type(_coconut_union_DCInfo, _coconut.collections.namedtuple("DC_Type", ()), _coconut.union_variant):  # the nature or genre of its content  #21 (line in Coconut source)
    __slots__ = ()  # the nature or genre of its content  #21 (line in Coconut source)
    _coconut_is_data = True  # the nature or genre of its content  #21 (line in Coconut source)
    __match_args__ = ()  # the nature or genre of its content  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # the nature or genre of its content  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # the nature or genre of its content  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # the nature or genre of its content  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # the nature or genre of its content  #21 (line in Coconut source)
    def __eq__(self, other):  # the nature or genre of its content  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # the nature or genre of its content  #21 (line in Coconut source)
    def __hash__(self):  # the nature or genre of its content  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # the nature or genre of its content  #21 (line in Coconut source)
    if not TYPE_CHECKING:  # the nature or genre of its content  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # the nature or genre of its content  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # the nature or genre of its content  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # the nature or genre of its content  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # the nature or genre of its content  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # the nature or genre of its content  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # the nature or genre of its content  #21 (line in Coconut source)

class DC_Format(_coconut_union_DCInfo, _coconut.collections.namedtuple("DC_Format", ()), _coconut.union_variant):  # its physical or digital manifestation  #22 (line in Coconut source)
    __slots__ = ()  # its physical or digital manifestation  #22 (line in Coconut source)
    _coconut_is_data = True  # its physical or digital manifestation  #22 (line in Coconut source)
    __match_args__ = ()  # its physical or digital manifestation  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # its physical or digital manifestation  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # its physical or digital manifestation  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # its physical or digital manifestation  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # its physical or digital manifestation  #22 (line in Coconut source)
    def __eq__(self, other):  # its physical or digital manifestation  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # its physical or digital manifestation  #22 (line in Coconut source)
    def __hash__(self):  # its physical or digital manifestation  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # its physical or digital manifestation  #22 (line in Coconut source)
    if not TYPE_CHECKING:  # its physical or digital manifestation  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # its physical or digital manifestation  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # its physical or digital manifestation  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # its physical or digital manifestation  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # its physical or digital manifestation  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # its physical or digital manifestation  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # its physical or digital manifestation  #22 (line in Coconut source)

class DC_Identifier(_coconut_union_DCInfo, _coconut.collections.namedtuple("DC_Identifier", ()), _coconut.union_variant):  # an unambiguous reference to it  #23 (line in Coconut source)
    __slots__ = ()  # an unambiguous reference to it  #23 (line in Coconut source)
    _coconut_is_data = True  # an unambiguous reference to it  #23 (line in Coconut source)
    __match_args__ = ()  # an unambiguous reference to it  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # an unambiguous reference to it  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # an unambiguous reference to it  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # an unambiguous reference to it  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # an unambiguous reference to it  #23 (line in Coconut source)
    def __eq__(self, other):  # an unambiguous reference to it  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # an unambiguous reference to it  #23 (line in Coconut source)
    def __hash__(self):  # an unambiguous reference to it  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # an unambiguous reference to it  #23 (line in Coconut source)
    if not TYPE_CHECKING:  # an unambiguous reference to it  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # an unambiguous reference to it  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # an unambiguous reference to it  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # an unambiguous reference to it  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # an unambiguous reference to it  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # an unambiguous reference to it  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # an unambiguous reference to it  #23 (line in Coconut source)

class DC_Source(_coconut_union_DCInfo, _coconut.collections.namedtuple("DC_Source", ()), _coconut.union_variant):  # a reference to what it's derived from  #24 (line in Coconut source)
    __slots__ = ()  # a reference to what it's derived from  #24 (line in Coconut source)
    _coconut_is_data = True  # a reference to what it's derived from  #24 (line in Coconut source)
    __match_args__ = ()  # a reference to what it's derived from  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # a reference to what it's derived from  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # a reference to what it's derived from  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # a reference to what it's derived from  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # a reference to what it's derived from  #24 (line in Coconut source)
    def __eq__(self, other):  # a reference to what it's derived from  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # a reference to what it's derived from  #24 (line in Coconut source)
    def __hash__(self):  # a reference to what it's derived from  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # a reference to what it's derived from  #24 (line in Coconut source)
    if not TYPE_CHECKING:  # a reference to what it's derived from  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # a reference to what it's derived from  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # a reference to what it's derived from  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # a reference to what it's derived from  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # a reference to what it's derived from  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # a reference to what it's derived from  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # a reference to what it's derived from  #24 (line in Coconut source)

class DC_Language(_coconut_union_DCInfo, _coconut.collections.namedtuple("DC_Language", ()), _coconut.union_variant):  # the language of its content  #25 (line in Coconut source)
    __slots__ = ()  # the language of its content  #25 (line in Coconut source)
    _coconut_is_data = True  # the language of its content  #25 (line in Coconut source)
    __match_args__ = ()  # the language of its content  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # the language of its content  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # the language of its content  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # the language of its content  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # the language of its content  #25 (line in Coconut source)
    def __eq__(self, other):  # the language of its content  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # the language of its content  #25 (line in Coconut source)
    def __hash__(self):  # the language of its content  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # the language of its content  #25 (line in Coconut source)
    if not TYPE_CHECKING:  # the language of its content  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # the language of its content  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # the language of its content  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # the language of its content  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # the language of its content  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # the language of its content  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # the language of its content  #25 (line in Coconut source)

class DC_Relation(_coconut_union_DCInfo, _coconut.collections.namedtuple("DC_Relation", ()), _coconut.union_variant):  # a reference to a related resource  #26 (line in Coconut source)
    __slots__ = ()  # a reference to a related resource  #26 (line in Coconut source)
    _coconut_is_data = True  # a reference to a related resource  #26 (line in Coconut source)
    __match_args__ = ()  # a reference to a related resource  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # a reference to a related resource  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # a reference to a related resource  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # a reference to a related resource  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # a reference to a related resource  #26 (line in Coconut source)
    def __eq__(self, other):  # a reference to a related resource  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # a reference to a related resource  #26 (line in Coconut source)
    def __hash__(self):  # a reference to a related resource  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # a reference to a related resource  #26 (line in Coconut source)
    if not TYPE_CHECKING:  # a reference to a related resource  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # a reference to a related resource  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # a reference to a related resource  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # a reference to a related resource  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # a reference to a related resource  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # a reference to a related resource  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # a reference to a related resource  #26 (line in Coconut source)

class DC_Coverage(_coconut_union_DCInfo, _coconut.collections.namedtuple("DC_Coverage", ()), _coconut.union_variant):  # the extent or scope of its content  #27 (line in Coconut source)
    __slots__ = ()  # the extent or scope of its content  #27 (line in Coconut source)
    _coconut_is_data = True  # the extent or scope of its content  #27 (line in Coconut source)
    __match_args__ = ()  # the extent or scope of its content  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # the extent or scope of its content  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # the extent or scope of its content  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # the extent or scope of its content  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # the extent or scope of its content  #27 (line in Coconut source)
    def __eq__(self, other):  # the extent or scope of its content  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # the extent or scope of its content  #27 (line in Coconut source)
    def __hash__(self):  # the extent or scope of its content  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # the extent or scope of its content  #27 (line in Coconut source)
    if not TYPE_CHECKING:  # the extent or scope of its content  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # the extent or scope of its content  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # the extent or scope of its content  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # the extent or scope of its content  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # the extent or scope of its content  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # the extent or scope of its content  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # the extent or scope of its content  #27 (line in Coconut source)

class DC_Rights(_coconut_union_DCInfo, _coconut.collections.namedtuple("DC_Rights", ()), _coconut.union_variant):  # the rights held in and over it  #28 (line in Coconut source)
    __slots__ = ()  # the rights held in and over it  #28 (line in Coconut source)
    _coconut_is_data = True  # the rights held in and over it  #28 (line in Coconut source)
    __match_args__ = ()  # the rights held in and over it  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # the rights held in and over it  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # the rights held in and over it  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # the rights held in and over it  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # the rights held in and over it  #28 (line in Coconut source)
    def __eq__(self, other):  # the rights held in and over it  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # the rights held in and over it  #28 (line in Coconut source)
    def __hash__(self):  # the rights held in and over it  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # the rights held in and over it  #28 (line in Coconut source)
    if not TYPE_CHECKING:  # the rights held in and over it  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # the rights held in and over it  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # the rights held in and over it  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # the rights held in and over it  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # the rights held in and over it  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # the rights held in and over it  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # the rights held in and over it  #28 (line in Coconut source)

class DC_Other(_coconut_union_DCInfo, _coconut.NamedTuple("DC_Other", [("tag", 'str')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('tag',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        tag: str  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tag,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tag',))  #29 (line in Coconut source)


if TYPE_CHECKING:  #10 (line in Coconut source)
    DCInfo: _coconut.typing.TypeAlias = DC_Title | DC_Creator | DC_Subject | DC_Description | DC_Publisher | DC_Contributor | DC_Date | DC_Type | DC_Format | DC_Identifier | DC_Source | DC_Language | DC_Relation | DC_Coverage | DC_Rights | DC_Other  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    _coconut_union_DCInfo.__union_variants__ = (DC_Title, DC_Creator, DC_Subject, DC_Description, DC_Publisher, DC_Contributor, DC_Date, DC_Type, DC_Format, DC_Identifier, DC_Source, DC_Language, DC_Relation, DC_Coverage, DC_Rights, DC_Other)  #10 (line in Coconut source)
    _coconut_union_DCInfo.__union__ = _coconut_union_DCInfo  #10 (line in Coconut source)
    DCInfo = _coconut_union_DCInfo  #10 (line in Coconut source)

@deriving(Ord, Read)  #32 (line in Coconut source)
class DCItem(_coconut.NamedTuple("DCItem", [("dcElt", 'DCInfo'), ("dcText", 'str')])):  #33 (line in Coconut source)
    """
    data DCItem = DCItem {dcElt :: DCInfo, dcText :: Text}
    """  #36 (line in Coconut source)


    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('dcElt', 'dcText')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        dcElt: DCInfo  #33 (line in Coconut source)
        dcText: str  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dcElt, dcText,) = _coconut.data_field_getters(2)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dcElt', 'dcText'))  #33 (line in Coconut source)

_INFOS: _coconut.typing.Sequence[DCInfo] = [  #39 (line in Coconut source)
    DC_Title(),  #40 (line in Coconut source)
    DC_Creator(),  #41 (line in Coconut source)
    DC_Subject(),  #42 (line in Coconut source)
    DC_Description(),  #43 (line in Coconut source)
    DC_Publisher(),  #44 (line in Coconut source)
    DC_Contributor(),  #45 (line in Coconut source)
    DC_Date(),  #46 (line in Coconut source)
    DC_Type(),  #47 (line in Coconut source)
    DC_Format(),  #48 (line in Coconut source)
    DC_Identifier(),  #49 (line in Coconut source)
    DC_Source(),  #50 (line in Coconut source)
    DC_Language(),  #51 (line in Coconut source)
    DC_Relation(),  #52 (line in Coconut source)
    DC_Coverage(),  #53 (line in Coconut source)
    DC_Rights()]  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)


if TYPE_CHECKING:  #58 (line in Coconut source)
    @_coconut_tco  #58 (line in Coconut source)
    def infoToTag(info: DCInfo) -> str:  #58 (line in Coconut source)
        """
    infoToTag :: DCInfo -> Text
    """  #58 (line in Coconut source)

        if _coconut.isinstance(info, DC_Other):  #63 (line in Coconut source)
            tag = info.tag  #63 (line in Coconut source)
            return tag  #63 (line in Coconut source)
        return type(info).__name__.removeprefix("DC_").lower()  #64 (line in Coconut source)


#: dc_element_names :: [Text]
else:  #58 (line in Coconut source)
    @_coconut_tco  #58 (line in Coconut source)
    @_coconut_match_params('0 info', {"info": 'DCInfo', "return": 'str'})  #58 (line in Coconut source)
    def infoToTag(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)
        """
    infoToTag :: DCInfo -> Text
    """  #58 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #58 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
        if not _coconut_match_check_0:  #63 (line in Coconut source)
            if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, DC_Other):  #63 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, DC_Other, 'DC_Other', 1)  #63 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #63 (line in Coconut source)
                        _coconut_match_set_name_tag = _coconut_match_temp_1[0]  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #63 (line in Coconut source)

                return tag  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("info" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("info")  #64 (line in Coconut source)
                _coconut_match_set_name_info = _coconut_match_temp_2  #64 (line in Coconut source)
                if not _coconut_match_kwargs:  #64 (line in Coconut source)
                    _coconut_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)
                info = _coconut_match_set_name_info  #64 (line in Coconut source)

                return _coconut_tail_call_of(type(info).__name__.removeprefix("DC_").lower)()  #64 (line in Coconut source)




        if _coconut_match_check_0 is False:  #58 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def infoToTag', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)




dc_element_names: _coconut.typing.Sequence[str] = [infoToTag(info) for info in _INFOS]  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)

_BY_TAG = dict(zip(dc_element_names, _INFOS))  #70 (line in Coconut source)


def tagToInfo(tag: str) -> DCInfo:  #73 (line in Coconut source)
    """
    tagToInfo :: Text -> DCInfo
    -- infoToTag's inverse (this isn't in Haskell's module)
    """  #77 (line in Coconut source)
    return (DC_Other(tag) if (__coconut_none_coalesce_0__ := _BY_TAG.get(tag)) is None else __coconut_none_coalesce_0__)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagToInfo)  #73 (line in Coconut source)


__all__ = [  #81 (line in Coconut source)
    "DCItem",  #82 (line in Coconut source)
    "DCInfo",  #83 (line in Coconut source)
    "DC_Title",  #84 (line in Coconut source)
    "DC_Creator",  #85 (line in Coconut source)
    "DC_Subject",  #86 (line in Coconut source)
    "DC_Description",  #87 (line in Coconut source)
    "DC_Publisher",  #88 (line in Coconut source)
    "DC_Contributor",  #89 (line in Coconut source)
    "DC_Date",  #90 (line in Coconut source)
    "DC_Type",  #91 (line in Coconut source)
    "DC_Format",  #92 (line in Coconut source)
    "DC_Identifier",  #93 (line in Coconut source)
    "DC_Source",  #94 (line in Coconut source)
    "DC_Language",  #95 (line in Coconut source)
    "DC_Relation",  #96 (line in Coconut source)
    "DC_Coverage",  #97 (line in Coconut source)
    "DC_Rights",  #98 (line in Coconut source)
    "DC_Other",  #99 (line in Coconut source)
    "infoToTag",  #100 (line in Coconut source)
    "tagToInfo",  #101 (line in Coconut source)
    "dc_element_names"]  #102 (line in Coconut source)
