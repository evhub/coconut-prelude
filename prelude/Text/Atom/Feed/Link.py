#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfb7954c7

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Text/Atom/Feed/Link.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Atom.Feed.Link (the feed package): the relations that a link can have to what it's in.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



from prelude.base.deriving import deriving  #5 (line in Coconut source)
from prelude.base.deriving import Ord  #5 (line in Coconut source)
from prelude.base.deriving import Read  #5 (line in Coconut source)


@deriving(Ord, Read)  #8 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('LinkRelation'))  #9 (line in Coconut source)
class _coconut_union_LinkRelation(_coconut.union_base):  #9 (line in Coconut source)
    """
    data LinkRelation = LinkAlternate | LinkCurrent | ... | LinkVia | LinkOther String
    """  #12 (line in Coconut source)
    __slots__ = ()  #9 (line in Coconut source)
    if TYPE_CHECKING:  #9 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LinkAlternate], _coconut.typing.Type[LinkCurrent], _coconut.typing.Type[LinkEnclosure], _coconut.typing.Type[LinkEdit], _coconut.typing.Type[LinkEditMedia], _coconut.typing.Type[LinkFirst], _coconut.typing.Type[LinkLast], _coconut.typing.Type[LinkLicense], _coconut.typing.Type[LinkNext], _coconut.typing.Type[LinkNextArchive], _coconut.typing.Type[LinkPayment], _coconut.typing.Type[LinkPrevArchive], _coconut.typing.Type[LinkPrevious], _coconut.typing.Type[LinkRelated], _coconut.typing.Type[LinkReplies], _coconut.typing.Type[LinkSelf], _coconut.typing.Type[LinkVia], _coconut.typing.Type[LinkOther]], ...]]'  #9 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LinkRelation]]'  #9 (line in Coconut source)
    else:  #9 (line in Coconut source)
        _coconut_union_variants = ('LinkAlternate', 'LinkCurrent', 'LinkEnclosure', 'LinkEdit', 'LinkEditMedia', 'LinkFirst', 'LinkLast', 'LinkLicense', 'LinkNext', 'LinkNextArchive', 'LinkPayment', 'LinkPrevArchive', 'LinkPrevious', 'LinkRelated', 'LinkReplies', 'LinkSelf', 'LinkVia', 'LinkOther')  #9 (line in Coconut source)
class LinkAlternate(_coconut_union_LinkRelation, _coconut.collections.namedtuple("LinkAlternate", ()), _coconut.union_variant):  # RFC 4287  #13 (line in Coconut source)
    __slots__ = ()  # RFC 4287  #13 (line in Coconut source)
    _coconut_is_data = True  # RFC 4287  #13 (line in Coconut source)
    __match_args__ = ()  # RFC 4287  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # RFC 4287  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # RFC 4287  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # RFC 4287  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # RFC 4287  #13 (line in Coconut source)
    def __eq__(self, other):  # RFC 4287  #13 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # RFC 4287  #13 (line in Coconut source)
    def __hash__(self):  # RFC 4287  #13 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # RFC 4287  #13 (line in Coconut source)
    if not TYPE_CHECKING:  # RFC 4287  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # RFC 4287  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # RFC 4287  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # RFC 4287  #13 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # RFC 4287  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # RFC 4287  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # RFC 4287  #13 (line in Coconut source)

class LinkCurrent(_coconut_union_LinkRelation, _coconut.collections.namedtuple("LinkCurrent", ()), _coconut.union_variant):  # RFC 5005  #14 (line in Coconut source)
    __slots__ = ()  # RFC 5005  #14 (line in Coconut source)
    _coconut_is_data = True  # RFC 5005  #14 (line in Coconut source)
    __match_args__ = ()  # RFC 5005  #14 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # RFC 5005  #14 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # RFC 5005  #14 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # RFC 5005  #14 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # RFC 5005  #14 (line in Coconut source)
    def __eq__(self, other):  # RFC 5005  #14 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # RFC 5005  #14 (line in Coconut source)
    def __hash__(self):  # RFC 5005  #14 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # RFC 5005  #14 (line in Coconut source)
    if not TYPE_CHECKING:  # RFC 5005  #14 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # RFC 5005  #14 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # RFC 5005  #14 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # RFC 5005  #14 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # RFC 5005  #14 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # RFC 5005  #14 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # RFC 5005  #14 (line in Coconut source)

class LinkEnclosure(_coconut_union_LinkRelation, _coconut.collections.namedtuple("LinkEnclosure", ()), _coconut.union_variant):  # RFC 4287  #15 (line in Coconut source)
    __slots__ = ()  # RFC 4287  #15 (line in Coconut source)
    _coconut_is_data = True  # RFC 4287  #15 (line in Coconut source)
    __match_args__ = ()  # RFC 4287  #15 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # RFC 4287  #15 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # RFC 4287  #15 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # RFC 4287  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # RFC 4287  #15 (line in Coconut source)
    def __eq__(self, other):  # RFC 4287  #15 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # RFC 4287  #15 (line in Coconut source)
    def __hash__(self):  # RFC 4287  #15 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # RFC 4287  #15 (line in Coconut source)
    if not TYPE_CHECKING:  # RFC 4287  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # RFC 4287  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # RFC 4287  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # RFC 4287  #15 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # RFC 4287  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # RFC 4287  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # RFC 4287  #15 (line in Coconut source)

class LinkEdit(_coconut_union_LinkRelation, _coconut.collections.namedtuple("LinkEdit", ()), _coconut.union_variant):  # RFC 5023  #16 (line in Coconut source)
    __slots__ = ()  # RFC 5023  #16 (line in Coconut source)
    _coconut_is_data = True  # RFC 5023  #16 (line in Coconut source)
    __match_args__ = ()  # RFC 5023  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # RFC 5023  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # RFC 5023  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # RFC 5023  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # RFC 5023  #16 (line in Coconut source)
    def __eq__(self, other):  # RFC 5023  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # RFC 5023  #16 (line in Coconut source)
    def __hash__(self):  # RFC 5023  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # RFC 5023  #16 (line in Coconut source)
    if not TYPE_CHECKING:  # RFC 5023  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # RFC 5023  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # RFC 5023  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # RFC 5023  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # RFC 5023  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # RFC 5023  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # RFC 5023  #16 (line in Coconut source)

class LinkEditMedia(_coconut_union_LinkRelation, _coconut.collections.namedtuple("LinkEditMedia", ()), _coconut.union_variant):  # RFC 5023  #17 (line in Coconut source)
    __slots__ = ()  # RFC 5023  #17 (line in Coconut source)
    _coconut_is_data = True  # RFC 5023  #17 (line in Coconut source)
    __match_args__ = ()  # RFC 5023  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # RFC 5023  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # RFC 5023  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # RFC 5023  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # RFC 5023  #17 (line in Coconut source)
    def __eq__(self, other):  # RFC 5023  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # RFC 5023  #17 (line in Coconut source)
    def __hash__(self):  # RFC 5023  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # RFC 5023  #17 (line in Coconut source)
    if not TYPE_CHECKING:  # RFC 5023  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # RFC 5023  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # RFC 5023  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # RFC 5023  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # RFC 5023  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # RFC 5023  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # RFC 5023  #17 (line in Coconut source)

class LinkFirst(_coconut_union_LinkRelation, _coconut.collections.namedtuple("LinkFirst", ()), _coconut.union_variant):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ()  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)

class LinkLast(_coconut_union_LinkRelation, _coconut.collections.namedtuple("LinkLast", ()), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ()  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)

class LinkLicense(_coconut_union_LinkRelation, _coconut.collections.namedtuple("LinkLicense", ()), _coconut.union_variant):  # RFC 4946  #20 (line in Coconut source)
    __slots__ = ()  # RFC 4946  #20 (line in Coconut source)
    _coconut_is_data = True  # RFC 4946  #20 (line in Coconut source)
    __match_args__ = ()  # RFC 4946  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # RFC 4946  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # RFC 4946  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # RFC 4946  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # RFC 4946  #20 (line in Coconut source)
    def __eq__(self, other):  # RFC 4946  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # RFC 4946  #20 (line in Coconut source)
    def __hash__(self):  # RFC 4946  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # RFC 4946  #20 (line in Coconut source)
    if not TYPE_CHECKING:  # RFC 4946  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # RFC 4946  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # RFC 4946  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # RFC 4946  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # RFC 4946  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # RFC 4946  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # RFC 4946  #20 (line in Coconut source)

class LinkNext(_coconut_union_LinkRelation, _coconut.collections.namedtuple("LinkNext", ()), _coconut.union_variant):  # RFC 5005  #21 (line in Coconut source)
    __slots__ = ()  # RFC 5005  #21 (line in Coconut source)
    _coconut_is_data = True  # RFC 5005  #21 (line in Coconut source)
    __match_args__ = ()  # RFC 5005  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # RFC 5005  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # RFC 5005  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # RFC 5005  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # RFC 5005  #21 (line in Coconut source)
    def __eq__(self, other):  # RFC 5005  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # RFC 5005  #21 (line in Coconut source)
    def __hash__(self):  # RFC 5005  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # RFC 5005  #21 (line in Coconut source)
    if not TYPE_CHECKING:  # RFC 5005  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # RFC 5005  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # RFC 5005  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # RFC 5005  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # RFC 5005  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # RFC 5005  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # RFC 5005  #21 (line in Coconut source)

class LinkNextArchive(_coconut_union_LinkRelation, _coconut.collections.namedtuple("LinkNextArchive", ()), _coconut.union_variant):  # RFC 5005  #22 (line in Coconut source)
    __slots__ = ()  # RFC 5005  #22 (line in Coconut source)
    _coconut_is_data = True  # RFC 5005  #22 (line in Coconut source)
    __match_args__ = ()  # RFC 5005  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # RFC 5005  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # RFC 5005  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # RFC 5005  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # RFC 5005  #22 (line in Coconut source)
    def __eq__(self, other):  # RFC 5005  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # RFC 5005  #22 (line in Coconut source)
    def __hash__(self):  # RFC 5005  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # RFC 5005  #22 (line in Coconut source)
    if not TYPE_CHECKING:  # RFC 5005  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # RFC 5005  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # RFC 5005  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # RFC 5005  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # RFC 5005  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # RFC 5005  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # RFC 5005  #22 (line in Coconut source)

class LinkPayment(_coconut_union_LinkRelation, _coconut.collections.namedtuple("LinkPayment", ()), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ()  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

class LinkPrevArchive(_coconut_union_LinkRelation, _coconut.collections.namedtuple("LinkPrevArchive", ()), _coconut.union_variant):  # RFC 5005  #24 (line in Coconut source)
    __slots__ = ()  # RFC 5005  #24 (line in Coconut source)
    _coconut_is_data = True  # RFC 5005  #24 (line in Coconut source)
    __match_args__ = ()  # RFC 5005  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # RFC 5005  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # RFC 5005  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # RFC 5005  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # RFC 5005  #24 (line in Coconut source)
    def __eq__(self, other):  # RFC 5005  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # RFC 5005  #24 (line in Coconut source)
    def __hash__(self):  # RFC 5005  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # RFC 5005  #24 (line in Coconut source)
    if not TYPE_CHECKING:  # RFC 5005  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # RFC 5005  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # RFC 5005  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # RFC 5005  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # RFC 5005  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # RFC 5005  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # RFC 5005  #24 (line in Coconut source)

class LinkPrevious(_coconut_union_LinkRelation, _coconut.collections.namedtuple("LinkPrevious", ()), _coconut.union_variant):  # RFC 5005  #25 (line in Coconut source)
    __slots__ = ()  # RFC 5005  #25 (line in Coconut source)
    _coconut_is_data = True  # RFC 5005  #25 (line in Coconut source)
    __match_args__ = ()  # RFC 5005  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # RFC 5005  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # RFC 5005  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # RFC 5005  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # RFC 5005  #25 (line in Coconut source)
    def __eq__(self, other):  # RFC 5005  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # RFC 5005  #25 (line in Coconut source)
    def __hash__(self):  # RFC 5005  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # RFC 5005  #25 (line in Coconut source)
    if not TYPE_CHECKING:  # RFC 5005  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # RFC 5005  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # RFC 5005  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # RFC 5005  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # RFC 5005  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # RFC 5005  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # RFC 5005  #25 (line in Coconut source)

class LinkRelated(_coconut_union_LinkRelation, _coconut.collections.namedtuple("LinkRelated", ()), _coconut.union_variant):  # RFC 4287  #26 (line in Coconut source)
    __slots__ = ()  # RFC 4287  #26 (line in Coconut source)
    _coconut_is_data = True  # RFC 4287  #26 (line in Coconut source)
    __match_args__ = ()  # RFC 4287  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # RFC 4287  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # RFC 4287  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # RFC 4287  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # RFC 4287  #26 (line in Coconut source)
    def __eq__(self, other):  # RFC 4287  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # RFC 4287  #26 (line in Coconut source)
    def __hash__(self):  # RFC 4287  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # RFC 4287  #26 (line in Coconut source)
    if not TYPE_CHECKING:  # RFC 4287  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # RFC 4287  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # RFC 4287  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # RFC 4287  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # RFC 4287  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # RFC 4287  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # RFC 4287  #26 (line in Coconut source)

class LinkReplies(_coconut_union_LinkRelation, _coconut.collections.namedtuple("LinkReplies", ()), _coconut.union_variant):  # RFC 4685  #27 (line in Coconut source)
    __slots__ = ()  # RFC 4685  #27 (line in Coconut source)
    _coconut_is_data = True  # RFC 4685  #27 (line in Coconut source)
    __match_args__ = ()  # RFC 4685  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # RFC 4685  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # RFC 4685  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # RFC 4685  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # RFC 4685  #27 (line in Coconut source)
    def __eq__(self, other):  # RFC 4685  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # RFC 4685  #27 (line in Coconut source)
    def __hash__(self):  # RFC 4685  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # RFC 4685  #27 (line in Coconut source)
    if not TYPE_CHECKING:  # RFC 4685  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # RFC 4685  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # RFC 4685  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # RFC 4685  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # RFC 4685  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # RFC 4685  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # RFC 4685  #27 (line in Coconut source)

class LinkSelf(_coconut_union_LinkRelation, _coconut.collections.namedtuple("LinkSelf", ()), _coconut.union_variant):  # RFC 4287  #28 (line in Coconut source)
    __slots__ = ()  # RFC 4287  #28 (line in Coconut source)
    _coconut_is_data = True  # RFC 4287  #28 (line in Coconut source)
    __match_args__ = ()  # RFC 4287  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # RFC 4287  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # RFC 4287  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # RFC 4287  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # RFC 4287  #28 (line in Coconut source)
    def __eq__(self, other):  # RFC 4287  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # RFC 4287  #28 (line in Coconut source)
    def __hash__(self):  # RFC 4287  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # RFC 4287  #28 (line in Coconut source)
    if not TYPE_CHECKING:  # RFC 4287  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # RFC 4287  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # RFC 4287  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # RFC 4287  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # RFC 4287  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # RFC 4287  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # RFC 4287  #28 (line in Coconut source)

class LinkVia(_coconut_union_LinkRelation, _coconut.collections.namedtuple("LinkVia", ()), _coconut.union_variant):  # RFC 4287  #29 (line in Coconut source)
    __slots__ = ()  # RFC 4287  #29 (line in Coconut source)
    _coconut_is_data = True  # RFC 4287  #29 (line in Coconut source)
    __match_args__ = ()  # RFC 4287  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # RFC 4287  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # RFC 4287  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # RFC 4287  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # RFC 4287  #29 (line in Coconut source)
    def __eq__(self, other):  # RFC 4287  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # RFC 4287  #29 (line in Coconut source)
    def __hash__(self):  # RFC 4287  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # RFC 4287  #29 (line in Coconut source)
    if not TYPE_CHECKING:  # RFC 4287  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # RFC 4287  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # RFC 4287  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # RFC 4287  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # RFC 4287  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # RFC 4287  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # RFC 4287  #29 (line in Coconut source)

class LinkOther(_coconut_union_LinkRelation, _coconut.NamedTuple("LinkOther", [("relation", 'str')]), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('relation',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        relation: str  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (relation,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('relation',))  #30 (line in Coconut source)


if TYPE_CHECKING:  #9 (line in Coconut source)
    LinkRelation: _coconut.typing.TypeAlias = LinkAlternate | LinkCurrent | LinkEnclosure | LinkEdit | LinkEditMedia | LinkFirst | LinkLast | LinkLicense | LinkNext | LinkNextArchive | LinkPayment | LinkPrevArchive | LinkPrevious | LinkRelated | LinkReplies | LinkSelf | LinkVia | LinkOther  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    _coconut_union_LinkRelation.__union_variants__ = (LinkAlternate, LinkCurrent, LinkEnclosure, LinkEdit, LinkEditMedia, LinkFirst, LinkLast, LinkLicense, LinkNext, LinkNextArchive, LinkPayment, LinkPrevArchive, LinkPrevious, LinkRelated, LinkReplies, LinkSelf, LinkVia, LinkOther)  #9 (line in Coconut source)
    _coconut_union_LinkRelation.__union__ = _coconut_union_LinkRelation  #9 (line in Coconut source)
    LinkRelation = _coconut_union_LinkRelation  #9 (line in Coconut source)

if TYPE_CHECKING:  #33 (line in Coconut source)
    @_coconut_tco  #33 (line in Coconut source)
    def showLinkRelation(relation: LinkRelation) -> str:  #33 (line in Coconut source)
        """
    showLinkRelation :: LinkRelation -> String
    """  #33 (line in Coconut source)

        if _coconut.isinstance(relation, LinkOther):  #38 (line in Coconut source)
            _coconut_case_relation_0 = relation.relation  #38 (line in Coconut source)
            return _coconut_case_relation_0  #38 (line in Coconut source)
        if _coconut.isinstance(relation, LinkEditMedia):  #39 (line in Coconut source)
            return "edit-media"  #39 (line in Coconut source)
        if _coconut.isinstance(relation, LinkNextArchive):  #40 (line in Coconut source)
            return "next-archive"  #40 (line in Coconut source)
        if _coconut.isinstance(relation, LinkPrevArchive):  #41 (line in Coconut source)
            return "prev-archive"  #41 (line in Coconut source)
        return type(relation).__name__.removeprefix("Link").lower()  #42 (line in Coconut source)


else:  #33 (line in Coconut source)
    @_coconut_tco  #33 (line in Coconut source)
    @_coconut_match_params('0 relation', {"relation": 'LinkRelation', "return": 'str'})  #33 (line in Coconut source)
    def showLinkRelation(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #33 (line in Coconut source)
        """
    showLinkRelation :: LinkRelation -> String
    """  #33 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #33 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #33 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #33 (line in Coconut source)
        if not _coconut_match_check_0:  #38 (line in Coconut source)
            if _coconut_match_args_len == 1:  #38 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #38 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, LinkOther):  #38 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, LinkOther, 'LinkOther', 1)  #38 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #38 (line in Coconut source)
                        _coconut_match_set_name_relation = _coconut_match_temp_1[0]  #38 (line in Coconut source)
                        if not _coconut_match_kwargs:  #38 (line in Coconut source)
                            _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                relation = _coconut_match_set_name_relation  #38 (line in Coconut source)

                return relation  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            if _coconut_match_args_len == 1:  #39 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #39 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, LinkEditMedia):  #39 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, LinkEditMedia, 'LinkEditMedia', 0)  #39 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)

                return "edit-media"  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            if _coconut_match_args_len == 1:  #40 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #40 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, LinkNextArchive):  #40 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, LinkNextArchive, 'LinkNextArchive', 0)  #40 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)

                return "next-archive"  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            if _coconut_match_args_len == 1:  #41 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #41 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, LinkPrevArchive):  #41 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, LinkPrevArchive, 'LinkPrevArchive', 0)  #41 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #41 (line in Coconut source)
                        if not _coconut_match_kwargs:  #41 (line in Coconut source)
                            _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)

                return "prev-archive"  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("relation" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("relation")  #42 (line in Coconut source)
                _coconut_match_set_name_relation = _coconut_match_temp_8  #42 (line in Coconut source)
                if not _coconut_match_kwargs:  #42 (line in Coconut source)
                    _coconut_match_check_0 = True  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                relation = _coconut_match_set_name_relation  #42 (line in Coconut source)

                return _coconut_tail_call_of(type(relation).__name__.removeprefix("Link").lower)()  #42 (line in Coconut source)



        if _coconut_match_check_0 is False:  #33 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showLinkRelation', _coconut_match_args, _coconut_match_kwargs)  #33 (line in Coconut source)




def showLinkAttr(relation: LinkRelation, value: str) -> str:  #45 (line in Coconut source)
    """
    showLinkAttr :: LinkRelation -> String -> String
    -- an attribute that has the relation's name
    """  #49 (line in Coconut source)
    return f'''{showLinkRelation(relation)}="{value.replace('"', "&quot;")}"'''  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showLinkAttr)  #45 (line in Coconut source)


__all__ = [  #53 (line in Coconut source)
    "LinkRelation",  #54 (line in Coconut source)
    "LinkAlternate",  #55 (line in Coconut source)
    "LinkCurrent",  #56 (line in Coconut source)
    "LinkEnclosure",  #57 (line in Coconut source)
    "LinkEdit",  #58 (line in Coconut source)
    "LinkEditMedia",  #59 (line in Coconut source)
    "LinkFirst",  #60 (line in Coconut source)
    "LinkLast",  #61 (line in Coconut source)
    "LinkLicense",  #62 (line in Coconut source)
    "LinkNext",  #63 (line in Coconut source)
    "LinkNextArchive",  #64 (line in Coconut source)
    "LinkPayment",  #65 (line in Coconut source)
    "LinkPrevArchive",  #66 (line in Coconut source)
    "LinkPrevious",  #67 (line in Coconut source)
    "LinkRelated",  #68 (line in Coconut source)
    "LinkReplies",  #69 (line in Coconut source)
    "LinkSelf",  #70 (line in Coconut source)
    "LinkVia",  #71 (line in Coconut source)
    "LinkOther",  #72 (line in Coconut source)
    "showLinkRelation",  #73 (line in Coconut source)
    "showLinkAttr"]  #74 (line in Coconut source)
