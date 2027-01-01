#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6746af2f

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Codec/Xlsx/Writer/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Xlsx.Writer (the xlsx package): a workbook as a file.

    unIO(writeFile("people.xlsx", fromXlsx(time, xlsx)))  # (Data.ByteString's)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
import posixpath as _posixpath  #8 (line in Coconut source)

from prelude.base.types import error  #10 (line in Coconut source)
import prelude.Codec.Archive.Zip as _Zip  #11 (line in Coconut source)
from prelude.Codec.Xlsx.Types import AutomaticHeight  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Cell  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CellBool  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CellDouble  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CellError  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CellRich  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CellText  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CellValue  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CellFormula  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import ChartSpace  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Comment  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import CustomHeight  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import DateBase1904  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Drawing  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Graphic  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import NormalFormula  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import RichTextRun  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import RowProperties  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import SharedFormula  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import SharedFormulaOptions  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Variant  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Worksheet  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import Xlsx  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import fromSingleCellRefNoting  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import singleCellRef  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import toRows  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import chartSpaceToDocument  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import drawingToDocument  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import tableToDocument  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types import variantToElement  #12 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import NAMESPACES  #44 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import document  #44 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import escaped  #44 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import listed  #44 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import relation_type  #44 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import tag  #44 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import text_element  #44 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import to_text  #44 (line in Coconut source)
from prelude.Codec.Xlsx.Writer.PivotTable import renderPivotTableFiles  #47 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #48 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToNominalDiffTime  #48 (line in Coconut source)
from prelude.Data.Time.Clock.POSIX import posixSecondsToUTCTime  #49 (line in Coconut source)
from prelude.Data.Time.Format import defaultTimeLocale  #50 (line in Coconut source)
from prelude.Data.Time.Format import formatTime  #50 (line in Coconut source)


class _File(_coconut.NamedTuple("_File", [("path", 'str'), ("contentType", 'str'), ("relation", 'str'), ("contents", 'bytes')])):  #53 (line in Coconut source)
    """A file in the archive, and what the files that it belongs to call it."""  #54 (line in Coconut source)


    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('path', 'contentType', 'relation', 'contents')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        path: str  #53 (line in Coconut source)
        contentType: str  #53 (line in Coconut source)
        relation: str  #53 (line in Coconut source)
        contents: bytes  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, contentType, relation, contents,) = _coconut.data_field_getters(4)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'contentType', 'relation', 'contents'))  #53 (line in Coconut source)

def _sml(name: str) -> str:  #57 (line in Coconut source)
    return f"application/vnd.openxmlformats-officedocument.spreadsheetml.{name}+xml"  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sml)  #57 (line in Coconut source)


_RELATIONSHIPS = "application/vnd.openxmlformats-package.relationships+xml"  #61 (line in Coconut source)
_OFFICE = "application/vnd.openxmlformats-officedocument."  #62 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def relationships(inside: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, str, str])]) -> bytes:  #65 (line in Coconut source)
    """The ids of files, what they are, and where they are."""  #66 (line in Coconut source)
    return _coconut_tail_call_of(document)(  #67 (line in Coconut source)
        "rel=",  #68 (line in Coconut source)
        "Relationships", {}, *[  #69 (line in Coconut source)
            tag("Relationship", {  #72 (line in Coconut source)
                "Id": i,  #73 (line in Coconut source)
                "Type": kind if ":" in kind else relation_type(kind),  #74 (line in Coconut source)
                "Target": target})  #75 (line in Coconut source)
            for i, kind, target in inside])  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(relationships)  #65 (line in Coconut source)


def _relations_of(path: str, files: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _File])]) -> T.List[_File]:  #82 (line in Coconut source)
    """The file that says which others a file has, if it has any."""  #83 (line in Coconut source)
    _coconut_where_folder_0, _coconut_where_name_0 = _posixpath.split(path)  #93 (line in Coconut source)


    return [] if not files else [_File(  #84 (line in Coconut source)
        f"{_coconut_where_folder_0}/_rels/{_coconut_where_name_0}.rels",  #85 (line in Coconut source)
        _RELATIONSHIPS,  #86 (line in Coconut source)
        "relationships",  #87 (line in Coconut source)
        relationships(  #88 (line in Coconut source)
            ((i, file.relation, _posixpath.relpath(file.path, _coconut_where_folder_0))  #89 (line in Coconut source)
            for i, file in files))),]  #90 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_relations_of)  #82 (line in Coconut source)


def _numbered(files: _coconut.typing.Sequence[_File], start: int=1) -> T.List[(_coconut.typing.Tuple[str, _File])]:  #96 (line in Coconut source)
    return [(f"rId{i}", file) for i, file in enumerate(files, start)]  #97 (line in Coconut source)


# Cells:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numbered)  #96 (line in Coconut source)


if TYPE_CHECKING:  #103 (line in Coconut source)
    _Shared = _coconut.TypeAliasType("_Shared", 'T.Mapping[_coconut.Union[str, (_coconut.typing.Tuple[RichTextRun, ...])], int]')  # type: _coconut.typing.TypeAlias  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    _Shared = _coconut_type_alias('_Shared', 'T.Mapping[_coconut.Union[str, (_coconut.typing.Tuple[RichTextRun, ...])], int]', _coconut.globals())  #103 (line in Coconut source)



if TYPE_CHECKING:  #106 (line in Coconut source)
    def _shared_key(x: _coconut.typing.Optional[CellValue]) -> T.Any:  #106 (line in Coconut source)
        """What's in the shared strings for a value, if it is there."""  #106 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, CellText, 'CellText', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, CellRich, 'CellRich', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        if _coconut.isinstance(x, CellText):  #109 (line in Coconut source)
            s = _coconut.data_fields_tuple(_coconut.fields_of(CellText)(x))[0]  #109 (line in Coconut source)
            return s  #109 (line in Coconut source)
        if _coconut.isinstance(x, CellRich):  #110 (line in Coconut source)
            runs = _coconut.data_fields_tuple(_coconut.fields_of(CellRich)(x))[0]  #110 (line in Coconut source)
            return tuple(runs)  #110 (line in Coconut source)
        return None  #111 (line in Coconut source)


else:  #106 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": '_coconut.typing.Optional[CellValue]', "return": 'T.Any'})  #106 (line in Coconut source)
    def _shared_key(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)
        """What's in the shared strings for a value, if it is there."""  #106 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #106 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #106 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
        if not _coconut_match_check_0:  #109 (line in Coconut source)
            if _coconut_match_args_len == 1:  #109 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #109 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, CellText if TYPE_CHECKING or _coconut_type(CellText) is _coconut_type else _coconut_checkable(CellText)):  #109 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, CellText, 'CellText', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #109 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_1[0]  #109 (line in Coconut source)
                        if not _coconut_match_kwargs:  #109 (line in Coconut source)
                            _coconut_match_check_0 = True  #109 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #109 (line in Coconut source)
                        _coconut_match_check_0 = None  #109 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, CellText, 'CellText', 1, ())  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)
                s = _coconut_match_set_name_s  #109 (line in Coconut source)

                return s  #109 (line in Coconut source)

        if not _coconut_match_check_0:  #110 (line in Coconut source)
            if _coconut_match_args_len == 1:  #110 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, CellRich if TYPE_CHECKING or _coconut_type(CellRich) is _coconut_type else _coconut_checkable(CellRich)):  #110 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, CellRich, 'CellRich', 1)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #110 (line in Coconut source)
                        _coconut_match_set_name_runs = _coconut_match_temp_3[0]  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_0 = True  #110 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #110 (line in Coconut source)
                        _coconut_match_check_0 = None  #110 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, CellRich, 'CellRich', 1, ())  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)
                runs = _coconut_match_set_name_runs  #110 (line in Coconut source)

                return tuple(runs)  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            if _coconut_match_args_len == 1:  #111 (line in Coconut source)
                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                    _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)

                return None  #111 (line in Coconut source)



        if not _coconut_match_check_0:  #106 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shared_key', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #106 (line in Coconut source)




def _shared_strings(sheets: _coconut.typing.Iterable[Worksheet]) -> _Shared:  #114 (line in Coconut source)
    """A number for each string."""  #115 (line in Coconut source)
    return {key: i for i, key in enumerate(dict.fromkeys(  #116 (line in Coconut source)
        (key for sheet in sheets for _, row in toRows(sheet.cells) for _, cell in row  #117 (line in Coconut source)
        for key in (_shared_key(cell.value),) if key is not None)))}  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shared_strings)  #114 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def shared_strings_document(strings: _coconut.typing.Iterable[(_coconut.typing.Union[str, (_coconut.typing.Tuple[RichTextRun, ...])])]) -> bytes:  #122 (line in Coconut source)
    return _coconut_tail_call_of(document)("=", "sst", {}, *[  #123 (line in Coconut source)
        tag("si", {}, text_element("t", x) if (_coconut.isinstance)(x, str) else (  #124 (line in Coconut source)
            "".join([run.__toXML__("r") for run in x])))  #125 (line in Coconut source)
        for x in strings])  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shared_strings_document)  #122 (line in Coconut source)


if TYPE_CHECKING:  #131 (line in Coconut source)
    @_coconut_tco  #131 (line in Coconut source)
    def value_text(x: CellValue, shared: T.Mapping[T.Any, int]) -> (_coconut.typing.Tuple[_coconut.typing.Optional[str], str]):  #131 (line in Coconut source)
        """The type of a value in a cell, and its text."""  #131 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, CellDouble, 'CellDouble', 1)  # type: _coconut_matched_fields  #134 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, CellBool, 'CellBool', 1)  # type: _coconut_matched_fields  #135 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, CellError, 'CellError', 1)  # type: _coconut_matched_fields  #136 (line in Coconut source)
        if _coconut.isinstance(x, CellDouble):  #134 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(CellDouble)(x))[0]  #134 (line in Coconut source)
            return (None, to_text(float(_coconut_case_x_0)))  #134 (line in Coconut source)
        if _coconut.isinstance(x, CellBool):  #135 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(CellBool)(x))[0]  #135 (line in Coconut source)
            return ("b", to_text(_coconut_case_x_1))  #135 (line in Coconut source)
        if _coconut.isinstance(x, CellError):  #136 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(CellError)(x))[0]  #136 (line in Coconut source)
            return ("e", to_text(_coconut_case_x_2))  #136 (line in Coconut source)
        _coconut_where_key_0 = _shared_key(x)  #142 (line in Coconut source)


        return (  #137 (line in Coconut source)
            ("s", str(shared[_coconut_where_key_0])) if _coconut_where_key_0 in shared  #138 (line in Coconut source)
            else ("str", _coconut_where_key_0) if (_coconut.isinstance)(_coconut_where_key_0, str)  #139 (line in Coconut source)
            else error("rich text has to be in the shared strings"))  #140 (line in Coconut source)

else:  #131 (line in Coconut source)
    @_coconut_tco  #131 (line in Coconut source)
    @_coconut_match_params('0 x, shared', {"x": 'CellValue', "shared": 'T.Mapping[T.Any, int]', "return": '(_coconut.typing.Tuple[_coconut.typing.Optional[str], str])'})  #131 (line in Coconut source)
    def value_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #131 (line in Coconut source)
        """The type of a value in a cell, and its text."""  #131 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #131 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #131 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #131 (line in Coconut source)
        if not _coconut_match_check_1:  #134 (line in Coconut source)
            if _coconut_match_args_len == 2:  #134 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #134 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, CellDouble if TYPE_CHECKING or _coconut_type(CellDouble) is _coconut_type else _coconut_checkable(CellDouble)):  #134 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, CellDouble, 'CellDouble', 1)  # type: _coconut_matched_fields  #134 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #134 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_1 = True  #134 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #134 (line in Coconut source)
                        _coconut_match_check_1 = None  #134 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_4, CellDouble, 'CellDouble', 1, ())  #134 (line in Coconut source)
            if _coconut_match_check_1:  #134 (line in Coconut source)
                x = _coconut_match_set_name_x  #134 (line in Coconut source)

                return (None, to_text(float(x)))  #134 (line in Coconut source)

        if not _coconut_match_check_1:  #135 (line in Coconut source)
            if _coconut_match_args_len == 2:  #135 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #135 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, CellBool if TYPE_CHECKING or _coconut_type(CellBool) is _coconut_type else _coconut_checkable(CellBool)):  #135 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, CellBool, 'CellBool', 1)  # type: _coconut_matched_fields  #135 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #135 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #135 (line in Coconut source)
                        if not _coconut_match_kwargs:  #135 (line in Coconut source)
                            _coconut_match_check_1 = True  #135 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #135 (line in Coconut source)
                        _coconut_match_check_1 = None  #135 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, CellBool, 'CellBool', 1, ())  #135 (line in Coconut source)
            if _coconut_match_check_1:  #135 (line in Coconut source)
                x = _coconut_match_set_name_x  #135 (line in Coconut source)

                return ("b", to_text(x))  #135 (line in Coconut source)

        if not _coconut_match_check_1:  #136 (line in Coconut source)
            if _coconut_match_args_len == 2:  #136 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #136 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, CellError if TYPE_CHECKING or _coconut_type(CellError) is _coconut_type else _coconut_checkable(CellError)):  #136 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, CellError, 'CellError', 1)  # type: _coconut_matched_fields  #136 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #136 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[0]  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_1 = True  #136 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #136 (line in Coconut source)
                        _coconut_match_check_1 = None  #136 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, CellError, 'CellError', 1, ())  #136 (line in Coconut source)
            if _coconut_match_check_1:  #136 (line in Coconut source)
                x = _coconut_match_set_name_x  #136 (line in Coconut source)

                return ("e", to_text(x))  #136 (line in Coconut source)

        if not _coconut_match_check_1:  #137 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("shared" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #137 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("shared")  #137 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #137 (line in Coconut source)
                _coconut_match_set_name_shared = _coconut_match_temp_11  #137 (line in Coconut source)
                if not _coconut_match_kwargs:  #137 (line in Coconut source)
                    _coconut_match_check_1 = True  #137 (line in Coconut source)
            if _coconut_match_check_1:  #137 (line in Coconut source)
                x = _coconut_match_set_name_x  #137 (line in Coconut source)
                shared = _coconut_match_set_name_shared  #137 (line in Coconut source)

                _coconut_where_key_0 = _shared_key(x)  #142 (line in Coconut source)


                if _coconut_where_key_0 in shared:  #138 (line in Coconut source)
                    return ("s", str(shared[_coconut_where_key_0]))  #138 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_where_key_0, str):  #139 (line in Coconut source)
                    return ("str", _coconut_where_key_0)  #139 (line in Coconut source)
                return _coconut_tail_call_of(error)("rich text has to be in the shared strings")  #140 (line in Coconut source)


        if not _coconut_match_check_1:  #131 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def value_text', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #131 (line in Coconut source)




if TYPE_CHECKING:  #145 (line in Coconut source)
    @_coconut_tco  #145 (line in Coconut source)
    def _formula_element(formula: _coconut.typing.Optional[CellFormula], options: T.Mapping[int, SharedFormulaOptions]) -> str:  #145 (line in Coconut source)
        """A cell's formula, with everything about a shared one if it's the first with it."""  #145 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #145 (line in Coconut source)
            if formula is None or _coconut.isinstance(formula, _coconut.unhandled_data_type(CellFormula, 3)[0] or CellFormula):  #145 (line in Coconut source)
                pass  #145 (line in Coconut source)
            else:  #145 (line in Coconut source)
                _coconut.match_must_be_total(formula)  #145 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, CellFormula, 'CellFormula', 3)  # type: _coconut_matched_fields  #152 (line in Coconut source)
        if formula is None:  #151 (line in Coconut source)
            return ""  #151 (line in Coconut source)
        if _coconut.isinstance(formula, CellFormula):  #152 (line in Coconut source)
            expression = _coconut.data_fields_tuple(_coconut.fields_of(CellFormula)(formula))[0]  #152 (line in Coconut source)
            names = _coconut.data_fields_tuple(_coconut.fields_of(CellFormula)(formula))[1]  #152 (line in Coconut source)
            calculate = _coconut.data_fields_tuple(_coconut.fields_of(CellFormula)(formula))[2]  #152 (line in Coconut source)
            _coconut_where_attributes_0, _coconut_where_text_0 = _formula_parts(expression, options)  #158 (line in Coconut source)


            return tag(  #153 (line in Coconut source)
                "f",  #154 (line in Coconut source)
                {"bx": names or None, "ca": calculate or None, **_coconut_where_attributes_0},  #155 (line in Coconut source)
                escaped(_coconut_where_text_0))  #156 (line in Coconut source)

        raise _coconut.NotImplementedError  #145 (line in Coconut source)
else:  #145 (line in Coconut source)
    @_coconut_tco  #145 (line in Coconut source)
    @_coconut_match_params('1 formula, options', {"formula": '_coconut.typing.Optional[CellFormula]', "options": 'T.Mapping[int, SharedFormulaOptions]', "return": 'str'})  #145 (line in Coconut source)
    def _formula_element(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #145 (line in Coconut source)
        """A cell's formula, with everything about a shared one if it's the first with it."""  #145 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #145 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #145 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #145 (line in Coconut source)
        if not _coconut_match_check_2:  #151 (line in Coconut source)
            if _coconut_match_args_len == 2:  #151 (line in Coconut source)
                if _coconut_match_args[0] is None:  #151 (line in Coconut source)
                    if not _coconut_match_kwargs:  #151 (line in Coconut source)
                        _coconut_match_check_2 = True  #151 (line in Coconut source)
            if _coconut_match_check_2:  #151 (line in Coconut source)

                return ""  #151 (line in Coconut source)

        if not _coconut_match_check_2:  #152 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("options" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #152 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("options")  #152 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, CellFormula if TYPE_CHECKING or _coconut_type(CellFormula) is _coconut_type else _coconut_checkable(CellFormula)):  #152 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, CellFormula, 'CellFormula', 3)  # type: _coconut_matched_fields  #152 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_13  #152 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #152 (line in Coconut source)
                        _coconut_match_set_name_expression = _coconut_match_temp_14[0]  #152 (line in Coconut source)
                        _coconut_match_set_name_names = _coconut_match_temp_14[1]  #152 (line in Coconut source)
                        _coconut_match_set_name_calculate = _coconut_match_temp_14[2]  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_2 = True  #152 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #152 (line in Coconut source)
                        _coconut_match_check_2 = None  #152 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_12, CellFormula, 'CellFormula', 3, ())  #152 (line in Coconut source)
            if _coconut_match_check_2:  #152 (line in Coconut source)
                expression = _coconut_match_set_name_expression  #152 (line in Coconut source)
                names = _coconut_match_set_name_names  #152 (line in Coconut source)
                calculate = _coconut_match_set_name_calculate  #152 (line in Coconut source)
                options = _coconut_match_set_name_options  #152 (line in Coconut source)

                _coconut_where_attributes_0, _coconut_where_text_0 = _formula_parts(expression, options)  #158 (line in Coconut source)


                return _coconut_tail_call_of(tag)(  #153 (line in Coconut source)
                    "f",  #154 (line in Coconut source)
                    {"bx": names or None, "ca": calculate or None, **_coconut_where_attributes_0},  #155 (line in Coconut source)
                    escaped(_coconut_where_text_0))  #156 (line in Coconut source)


        if not _coconut_match_check_2:  #145 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _formula_element', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #145 (line in Coconut source)




if TYPE_CHECKING:  #161 (line in Coconut source)
    def _formula_parts(expression: T.Any, options: T.Mapping[int, SharedFormulaOptions]) -> (_coconut.typing.Tuple[T.Dict[str, T.Any], str]):  #161 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #161 (line in Coconut source)
            if _coconut.isinstance(expression, _coconut.unhandled_data_type(NormalFormula, 1)[0] or NormalFormula) or _coconut.isinstance(expression, _coconut.unhandled_data_type(SharedFormula, 1)[0] or SharedFormula):  #161 (line in Coconut source)
                pass  #161 (line in Coconut source)
            else:  #161 (line in Coconut source)
                _coconut.match_must_be_total(expression)  #161 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, NormalFormula, 'NormalFormula', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, SharedFormula, 'SharedFormula', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, SharedFormula, 'SharedFormula', 1)  # type: _coconut_matched_fields  #169 (line in Coconut source)
        if _coconut.isinstance(expression, NormalFormula):  #166 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(NormalFormula)(expression))[0]  #166 (line in Coconut source)
            return ({}, text)  #166 (line in Coconut source)
        _coconut_case_item_0 = expression  #167 (line in Coconut source)
        if _coconut.bool():  #167 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, SharedFormula)  #167 (line in Coconut source)
            _coconut_case_i_0 = _coconut.data_fields_tuple(_coconut.fields_of(SharedFormula)(_coconut_case_item_0))[0]  #167 (line in Coconut source)
            if _coconut_case_i_0 in options:  #167 (line in Coconut source)
                return ({"t": "shared", "ref": options[_coconut_case_i_0].ref, "si": _coconut_case_i_0}, options[_coconut_case_i_0].expression)  #168 (line in Coconut source)
        if _coconut.isinstance(expression, SharedFormula):  #169 (line in Coconut source)
            _coconut_case_i_1 = _coconut_sentinel  #169 (line in Coconut source)
            return ({"t": "shared", "si": _coconut_case_i_1}, "")  #169 (line in Coconut source)


        raise _coconut.NotImplementedError  #161 (line in Coconut source)
else:  #161 (line in Coconut source)
    @_coconut_match_params('1 expression, options', {"expression": 'T.Any', "options": 'T.Mapping[int, SharedFormulaOptions]', "return": '(_coconut.typing.Tuple[T.Dict[str, T.Any], str])'})  #161 (line in Coconut source)
    def _formula_parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #161 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #161 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #161 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #161 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #161 (line in Coconut source)
        if not TYPE_CHECKING:  #161 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_sentinel  #161 (line in Coconut source)
        if not _coconut_match_check_3:  #166 (line in Coconut source)
            if _coconut_match_args_len == 2:  #166 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #166 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, NormalFormula if TYPE_CHECKING or _coconut_type(NormalFormula) is _coconut_type else _coconut_checkable(NormalFormula)):  #166 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, NormalFormula, 'NormalFormula', 1)  # type: _coconut_matched_fields  #166 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #166 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_17[0]  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_3 = True  #166 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #166 (line in Coconut source)
                        _coconut_match_check_3 = None  #166 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_16, NormalFormula, 'NormalFormula', 1, ())  #166 (line in Coconut source)
            if _coconut_match_check_3:  #166 (line in Coconut source)
                text = _coconut_match_set_name_text  #166 (line in Coconut source)

                return ({}, text)  #166 (line in Coconut source)

        if not _coconut_match_check_3:  #167 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #167 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("options" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #167 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("options")  #167 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, SharedFormula if TYPE_CHECKING or _coconut_type(SharedFormula) is _coconut_type else _coconut_checkable(SharedFormula)):  #167 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_18, SharedFormula, 'SharedFormula', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_19  #167 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #167 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_15[0]  #167 (line in Coconut source)
                        if not _coconut_match_kwargs:  #167 (line in Coconut source)
                            _coconut_match_check_3 = True  #167 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #167 (line in Coconut source)
                        _coconut_match_check_3 = None  #167 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_18, SharedFormula, 'SharedFormula', 1, ())  #167 (line in Coconut source)
            if _coconut_match_check_3:  #167 (line in Coconut source)
                i = _coconut_match_set_name_i  #167 (line in Coconut source)
                options = _coconut_match_set_name_options  #167 (line in Coconut source)
                if i in options:  #167 (line in Coconut source)

                    return ({"t": "shared", "ref": options[i].ref, "si": i}, options[i].expression)  #168 (line in Coconut source)
                else:  #167 (line in Coconut source)
                    _coconut_match_check_3 = False  #167 (line in Coconut source)

        if not _coconut_match_check_3:  #169 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #169 (line in Coconut source)
            if _coconut_match_args_len == 2:  #169 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #169 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_15 is _coconut_match_temp_20 or _coconut.isinstance(_coconut_match_temp_20, SharedFormula if TYPE_CHECKING or _coconut_type(SharedFormula) is _coconut_type else _coconut_checkable(SharedFormula))):  #169 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, SharedFormula, 'SharedFormula', 1) if TYPE_CHECKING or _coconut_match_temp_15 is not _coconut_match_temp_20 else _coconut_match_temp_20  # type: _coconut_matched_fields  #169 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #169 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_21[0]  #169 (line in Coconut source)
                        if not _coconut_match_kwargs:  #169 (line in Coconut source)
                            _coconut_match_check_3 = True  #169 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #169 (line in Coconut source)
                        _coconut_match_check_3 = None  #169 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_20, SharedFormula, 'SharedFormula', 1, ())  #169 (line in Coconut source)
            if _coconut_match_check_3:  #169 (line in Coconut source)
                i = _coconut_match_set_name_i  #169 (line in Coconut source)

                return ({"t": "shared", "si": i}, "")  #169 (line in Coconut source)



        if not _coconut_match_check_3:  #161 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _formula_parts', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #161 (line in Coconut source)




@_coconut_tco  #172 (line in Coconut source)
def cell_element(  #172 (line in Coconut source)
    row: int,  #173 (line in Coconut source)
    column: int,  #174 (line in Coconut source)
    cell: Cell,  #175 (line in Coconut source)
    shared: T.Mapping[T.Any, int],  #176 (line in Coconut source)
    options: T.Mapping[int, SharedFormulaOptions]=frozendict()  #177 (line in Coconut source)
    ) -> str:  #178 (line in Coconut source)
    kind, text = (None, None) if cell.value is None else value_text(cell.value, shared)  #179 (line in Coconut source)
    return _coconut_tail_call_of(tag)(  #180 (line in Coconut source)
        "c",  #181 (line in Coconut source)
        {"r": singleCellRef((row, column)), "s": cell.style, "t": kind},  #182 (line in Coconut source)
        _formula_element(cell.formula, options),  #183 (line in Coconut source)
        "" if text is None else text_element("v", text))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cell_element)  #172 (line in Coconut source)


if TYPE_CHECKING:  #188 (line in Coconut source)
    def _height(x: T.Any) -> T.Dict[str, T.Any]:  #188 (line in Coconut source)

        _coconut_case_fields_9 = _coconut_match_fields(None, CustomHeight, 'CustomHeight', 1)  # type: _coconut_matched_fields  #190 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, AutomaticHeight, 'AutomaticHeight', 1)  # type: _coconut_matched_fields  #191 (line in Coconut source)
        if _coconut.isinstance(x, CustomHeight):  #190 (line in Coconut source)
            _coconut_case_x_3 = _coconut.data_fields_tuple(_coconut.fields_of(CustomHeight)(x))[0]  #190 (line in Coconut source)
            return {"ht": _coconut_case_x_3, "customHeight": True}  #190 (line in Coconut source)
        if _coconut.isinstance(x, AutomaticHeight):  #191 (line in Coconut source)
            _coconut_case_x_4 = _coconut.data_fields_tuple(_coconut.fields_of(AutomaticHeight)(x))[0]  #191 (line in Coconut source)
            return {"ht": _coconut_case_x_4}  #191 (line in Coconut source)
        return {}  #192 (line in Coconut source)


else:  #188 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'T.Any', "return": 'T.Dict[str, T.Any]'})  #188 (line in Coconut source)
    def _height(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #188 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #188 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #188 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #188 (line in Coconut source)
        if not _coconut_match_check_4:  #190 (line in Coconut source)
            if _coconut_match_args_len == 1:  #190 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #190 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, CustomHeight if TYPE_CHECKING or _coconut_type(CustomHeight) is _coconut_type else _coconut_checkable(CustomHeight)):  #190 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, CustomHeight, 'CustomHeight', 1)  # type: _coconut_matched_fields  #190 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #190 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23[0]  #190 (line in Coconut source)
                        if not _coconut_match_kwargs:  #190 (line in Coconut source)
                            _coconut_match_check_4 = True  #190 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #190 (line in Coconut source)
                        _coconut_match_check_4 = None  #190 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_22, CustomHeight, 'CustomHeight', 1, ())  #190 (line in Coconut source)
            if _coconut_match_check_4:  #190 (line in Coconut source)
                x = _coconut_match_set_name_x  #190 (line in Coconut source)

                return {"ht": x, "customHeight": True}  #190 (line in Coconut source)

        if not _coconut_match_check_4:  #191 (line in Coconut source)
            if _coconut_match_args_len == 1:  #191 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #191 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, AutomaticHeight if TYPE_CHECKING or _coconut_type(AutomaticHeight) is _coconut_type else _coconut_checkable(AutomaticHeight)):  #191 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, AutomaticHeight, 'AutomaticHeight', 1)  # type: _coconut_matched_fields  #191 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #191 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_25[0]  #191 (line in Coconut source)
                        if not _coconut_match_kwargs:  #191 (line in Coconut source)
                            _coconut_match_check_4 = True  #191 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #191 (line in Coconut source)
                        _coconut_match_check_4 = None  #191 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_24, AutomaticHeight, 'AutomaticHeight', 1, ())  #191 (line in Coconut source)
            if _coconut_match_check_4:  #191 (line in Coconut source)
                x = _coconut_match_set_name_x  #191 (line in Coconut source)

                return {"ht": x}  #191 (line in Coconut source)

        if not _coconut_match_check_4:  #192 (line in Coconut source)
            if _coconut_match_args_len == 1:  #192 (line in Coconut source)
                if not _coconut_match_kwargs:  #192 (line in Coconut source)
                    _coconut_match_check_4 = True  #192 (line in Coconut source)
            if _coconut_match_check_4:  #192 (line in Coconut source)

                return {}  #192 (line in Coconut source)



        if not _coconut_match_check_4:  #188 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _height', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #188 (line in Coconut source)




@_coconut_tco  #195 (line in Coconut source)
def row_element(row: int, properties: RowProperties, *cells: str) -> str:  #195 (line in Coconut source)
    return _coconut_tail_call_of(tag)(  #195 (line in Coconut source)
        "row", {  #196 (line in Coconut source)
            "r": row,  #198 (line in Coconut source)
            "s": properties.style,  #199 (line in Coconut source)
            "customFormat": None if properties.style is None else True,  #200 (line in Coconut source)
            "hidden": properties.hidden or None,  #201 (line in Coconut source)
            **_height(properties.height)},  #202 (line in Coconut source)
        *cells)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(row_element)  #195 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def _sheet_data(sheet: Worksheet, shared: _Shared) -> str:  #208 (line in Coconut source)
    """All of the rows that have anything in them, or any properties."""  #209 (line in Coconut source)
    cells = dict(toRows(sheet.cells))  #210 (line in Coconut source)
    # (the first cell with each shared formula has its text)
    first = {  #212 (line in Coconut source)
        cell.formula.expression.index: (row, column)  #213 (line in Coconut source)
        for row, inside in reversed(list(cells.items())) for column, cell in reversed(  #214 (line in Coconut source)
            inside)  #215 (line in Coconut source)
        if cell.formula is not None  #217 (line in Coconut source)
        and (isinstance)(cell.formula.expression, SharedFormula)}  #218 (line in Coconut source)

    def options_at(place: (_coconut.typing.Tuple[int, int])) -> T.Dict[int, SharedFormulaOptions]:  #221 (line in Coconut source)
        return {  #222 (line in Coconut source)
            i: options  #223 (line in Coconut source)
            for i, options in sheet.sharedFormulas.items()  #224 (line in Coconut source)
            if first.get(i) == place}  #225 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(options_at, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "T": lambda: T, "SharedFormulaOptions": lambda: SharedFormulaOptions})  #221 (line in Coconut source)


    return _coconut_tail_call_of(tag)("sheetData", {}, *[  #228 (line in Coconut source)
        row_element(  #229 (line in Coconut source)
            row,  #230 (line in Coconut source)
            sheet.rowPropertiesMap.get(row, RowProperties()), *[  #231 (line in Coconut source)
                cell_element(  #233 (line in Coconut source)
                    row,  #234 (line in Coconut source)
                    column,  #235 (line in Coconut source)
                    cell,  #236 (line in Coconut source)
                    shared,  #237 (line in Coconut source)
                    options_at(  #238 (line in Coconut source)
                        (row, column)  #239 (line in Coconut source)
                    ) if cell.formula is not None else frozendict())  #240 (line in Coconut source)
                for column, cell in cells.get(row, [])  #242 (line in Coconut source)
                # (a comment is somewhere else)
                if cell._replace(comment=None) != Cell()])  #244 (line in Coconut source)
        for row in sorted({*cells, *sheet.rowPropertiesMap})])  #247 (line in Coconut source)


# Comments:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sheet_data)  #208 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def _comments_document(comments: T.Mapping[str, Comment]) -> bytes:  #254 (line in Coconut source)
    authors = list(dict.fromkeys((comment.author for comment in comments.values())))  #255 (line in Coconut source)
    return _coconut_tail_call_of(document)(  #256 (line in Coconut source)
        "=",  #257 (line in Coconut source)
        "comments", {},  #258 (line in Coconut source)
        tag("authors", {}, *[text_element("author", author) for author in authors]),  #260 (line in Coconut source)
        tag("commentList", {}, *[  #261 (line in Coconut source)
            tag(  #262 (line in Coconut source)
                "comment",  #263 (line in Coconut source)
                {"ref": ref, "authorId": authors.index(comment.author)},  #264 (line in Coconut source)
                tag("text", {}, text_element("t", comment.text) if (_coconut.isinstance)(comment.text, str) else (  #265 (line in Coconut source)
                    "".join([run.__toXML__("r") for run in comment.text]))))  #266 (line in Coconut source)
            for ref, comment in comments.items()]))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comments_document)  #254 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def _comment_shape(ref: str, comment: Comment) -> str:  #274 (line in Coconut source)
    """The box that a comment is in, which is the only place that says if it's visible."""  #275 (line in Coconut source)
    row, column = fromSingleCellRefNoting(ref)  #276 (line in Coconut source)
    anchor = (column, 15, max(row - 2, 0), 10, column + 2, 15, row + 3, 4)  #277 (line in Coconut source)
    hidden = "" if comment.visible else ";visibility:hidden"  #278 (line in Coconut source)
    return _coconut_tail_call_of(tag)(  #279 (line in Coconut source)
        "v:shape", {  #280 (line in Coconut source)
            "id": f"comment{ref}",  #282 (line in Coconut source)
            "type": "#balloon",  #283 (line in Coconut source)
            "style": "position:absolute;width:auto" + hidden,  #284 (line in Coconut source)
            "fillcolor": "#ffffe1",  #285 (line in Coconut source)
            "o:insetmode": "auto"},  #286 (line in Coconut source)
        tag("v:fill", {"color2": "#ffffe1"}),  #288 (line in Coconut source)
        tag("v:shadow", {"color": "black", "obscured": "t"}),  #289 (line in Coconut source)
        tag("v:path", {"o:connecttype": "none"}),  #290 (line in Coconut source)
        tag("v:textbox", {"style": "mso-direction-alt:auto"}),  #291 (line in Coconut source)
        tag(  #292 (line in Coconut source)
            "x:ClientData",  #293 (line in Coconut source)
            {"ObjectType": "Note"},  #294 (line in Coconut source)
            tag("x:MoveWithCells", {}),  #295 (line in Coconut source)
            tag("x:SizeWithCells", {}),  #296 (line in Coconut source)
            tag("x:Anchor", {}, ", ".join(_coconut.map(str, anchor))),  #297 (line in Coconut source)
            tag("x:AutoFill", {}, "False"),  #298 (line in Coconut source)
            tag("x:Row", {}, str(row - 1)),  #299 (line in Coconut source)
            tag("x:Column", {}, str(column - 1)),  #300 (line in Coconut source)
            "" if not comment.visible else tag("x:Visible", {})))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comment_shape)  #274 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def _comment_shapes(comments: T.Mapping[str, Comment]) -> bytes:  #306 (line in Coconut source)
    return _coconut_tail_call_of(tag(  #307 (line in Coconut source)
        "xml", {  #308 (line in Coconut source)
            "xmlns:v": NAMESPACES["v"],  #310 (line in Coconut source)
            "xmlns:o": "urn:schemas-microsoft-com:office:office",  #311 (line in Coconut source)
            "xmlns:x": NAMESPACES["x"]},  #312 (line in Coconut source)
        tag(  #314 (line in Coconut source)
            "v:shapetype", {  #315 (line in Coconut source)
                "id": "balloon", "coordsize": "21600,21600", "o:spt": 202,  #317 (line in Coconut source)
                "path": "m,l,21600r21600,l21600,xe"},  #318 (line in Coconut source)
            tag("v:stroke", {"joinstyle": "miter"}),  #320 (line in Coconut source)
            tag("v:path", {"gradientshapeok": "t", "o:connecttype": "rect"})),  #321 (line in Coconut source)
        *[_comment_shape(ref, comment) for ref, comment in comments.items()]  #323 (line in Coconut source)
        ).encode)()  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comment_shapes)  #306 (line in Coconut source)


def _comment_files(n: int, sheet: Worksheet) -> T.List[_File]:  #327 (line in Coconut source)
    comments = {  #328 (line in Coconut source)
        singleCellRef(place): cell.comment for place, cell in sorted(  #329 (line in Coconut source)
            sheet.cells.items(), key=_coconut.operator.itemgetter((0)))  #330 (line in Coconut source)
        if cell.comment is not None}  #332 (line in Coconut source)
    return [] if not comments else [  #334 (line in Coconut source)
        _File(  #335 (line in Coconut source)
            f"xl/comments{n}.xml",  #336 (line in Coconut source)
            _sml("comments"),  #337 (line in Coconut source)
            "comments",  #338 (line in Coconut source)
            _comments_document(comments)),  #339 (line in Coconut source)
        _File(  #341 (line in Coconut source)
            f"xl/drawings/vmlDrawing{n}.vml",  #342 (line in Coconut source)
            _OFFICE + "vmlDrawing",  #343 (line in Coconut source)
            "vmlDrawing",  #344 (line in Coconut source)
            _comment_shapes(comments))]  #345 (line in Coconut source)


# Drawings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comment_files)  #327 (line in Coconut source)


def _drawing_files(n: int, drawing: Drawing) -> T.List[_File]:  #353 (line in Coconut source)
    """A drawing's file, and then what it needs."""  #354 (line in Coconut source)
    path = f"xl/drawings/drawing{n}.xml"  #355 (line in Coconut source)

    def file_of(i: int, obj: T.Any) -> _coconut.typing.Optional[_File]:  #357 (line in Coconut source)
        if (isinstance)(obj, Graphic):  #358 (line in Coconut source)
            return _File(  #359 (line in Coconut source)
                f"xl/charts/chart{n}_{i}.xml",  #360 (line in Coconut source)
                _OFFICE + "drawingml.chart+xml",  #361 (line in Coconut source)
                "chart",  #362 (line in Coconut source)
                chartSpaceToDocument(T.cast(ChartSpace, obj.chartSpace)))  #363 (line in Coconut source)
        image = obj.blipFill.imageInfo  #365 (line in Coconut source)
        return None if image is None else _File(  #366 (line in Coconut source)
            f"xl/media/{image.filename}", image.contentType, "image", image.contents)  #367 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(file_of, None, lambda: {"int": lambda: int, "T": lambda: T, "_coconut": lambda: _coconut, "_File": lambda: _File})  #357 (line in Coconut source)


    @_coconut_tco  #370 (line in Coconut source)
    def with_ref(ref: str, obj: T.Any, file: _coconut.typing.Optional[_File]) -> T.Any:  #370 (line in Coconut source)
        if (isinstance)(obj, Graphic):  #371 (line in Coconut source)
            return _coconut_tail_call_of(obj._replace)(chartSpace=ref)  #371 (line in Coconut source)
        if file is None:  #372 (line in Coconut source)
            return obj  #372 (line in Coconut source)
        return _coconut_tail_call_of(obj._replace)(blipFill=obj.blipFill._replace(imageInfo=ref))  #373 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_ref, None, lambda: {"str": lambda: str, "T": lambda: T, "_coconut": lambda: _coconut, "_File": lambda: _File})  #370 (line in Coconut source)


    files = [file_of(i, anchor.object) for i, anchor in enumerate(drawing.anchors, 1)]  #376 (line in Coconut source)
    anchors: T.List[T.Any] = [  #377 (line in Coconut source)
        T.cast(T.Any, anchor)._replace(object=with_ref(f"rId{i}", anchor.object, file))  #378 (line in Coconut source)
        for i, (anchor, file) in enumerate(zip(drawing.anchors, files), 1)]  #379 (line in Coconut source)
    needed = [(f"rId{i}", file) for i, file in enumerate(files, 1) if file is not None]  #381 (line in Coconut source)
    return [  #382 (line in Coconut source)
        _File(  #383 (line in Coconut source)
            path, _OFFICE + "drawing+xml", "drawing", drawingToDocument(Drawing(anchors))),  #384 (line in Coconut source)
        *_relations_of(path, needed),  #386 (line in Coconut source)
        *[file for _, file in needed]]  #387 (line in Coconut source)


# Sheets:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawing_files)  #353 (line in Coconut source)


def _ids_of(name: str, files: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, _File])]) -> T.List[str]:  #394 (line in Coconut source)
    return [i for i, file in files if file.relation == name]  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ids_of)  #394 (line in Coconut source)


def _sheet_files(  #398 (line in Coconut source)
    n: int,  #399 (line in Coconut source)
    sheet: Worksheet,  #400 (line in Coconut source)
    shared: _Shared,  #401 (line in Coconut source)
    pivots: T.List[_File],  #402 (line in Coconut source)
    first_table: int  #403 (line in Coconut source)
    ) -> T.List[_File]:  #404 (line in Coconut source)
    """A sheet's file, and then those that it needs."""  #405 (line in Coconut source)
    path = f"xl/worksheets/sheet{n}.xml"  #406 (line in Coconut source)
    drawing = [] if sheet.drawing is None else _drawing_files(n, sheet.drawing)  #407 (line in Coconut source)
    referenced = _numbered([  #408 (line in Coconut source)
        *_comment_files(n, sheet),  #409 (line in Coconut source)
        *drawing[:1],  #410 (line in Coconut source)
        *pivots, *[  #411 (line in Coconut source)
            _File(  #413 (line in Coconut source)
                f"xl/tables/table{i}.xml",  #414 (line in Coconut source)
                _sml("table"),  #415 (line in Coconut source)
                "table",  #416 (line in Coconut source)
                tableToDocument(table, i))  #417 (line in Coconut source)
            for i, table in enumerate(sheet.tables, first_table)]])  #419 (line in Coconut source)

    @_coconut_tco  #423 (line in Coconut source)
    def optional(name: str, part: T.Any) -> str:  #423 (line in Coconut source)
        if part is None:  #424 (line in Coconut source)
            return ""  #424 (line in Coconut source)
        return _coconut_tail_call_of(part.__toXML__)(name)  #424 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional, None, lambda: {"str": lambda: str, "T": lambda: T})  #423 (line in Coconut source)


    contents = document(  #427 (line in Coconut source)
        "= r",  #428 (line in Coconut source)
        "worksheet", {},  #429 (line in Coconut source)
        *([] if sheet.sheetViews is None else [  #431 (line in Coconut source)
            listed(  #432 (line in Coconut source)
                "sheetViews", [view.__toXML__("sheetView") for view in sheet.sheetViews]),]),  #433 (line in Coconut source)
        listed(  #436 (line in Coconut source)
            "cols", [columns.__toXML__("col") for columns in sheet.columnsProperties]),  #437 (line in Coconut source)
        _sheet_data(sheet, shared),  #439 (line in Coconut source)
        optional("sheetProtection", sheet.protection),  #440 (line in Coconut source)
        optional("autoFilter", sheet.autoFilter),  #441 (line in Coconut source)
        listed(  #442 (line in Coconut source)
            "mergeCells", [tag("mergeCell", {"ref": ref}) for ref in sheet.merges], True), *[  #443 (line in Coconut source)
            tag(  #446 (line in Coconut source)
                "conditionalFormatting",  #447 (line in Coconut source)
                {"sqref": ref},  #448 (line in Coconut source)
                *[rule.__toXML__("cfRule") for rule in rules])  #449 (line in Coconut source)
            for ref, rules in sheet.conditionalFormattings.items()],  #451 (line in Coconut source)
        listed(  #453 (line in Coconut source)
            "dataValidations", [  #454 (line in Coconut source)
                validation.__toXML__("dataValidation", {"sqref": ref})  #456 (line in Coconut source)
                for ref, validation in sheet.dataValidations.items()],  #457 (line in Coconut source)
            True),  #459 (line in Coconut source)
        optional("pageSetup", sheet.pageSetup),  #461 (line in Coconut source)
        *[tag("drawing", {"r:id": i}) for i in _ids_of("drawing", referenced)],  #462 (line in Coconut source)
        *[tag("legacyDrawing", {"r:id": i}) for i in _ids_of("vmlDrawing", referenced)],  #463 (line in Coconut source)
        listed(  #464 (line in Coconut source)
            "tableParts",  #465 (line in Coconut source)
            [tag("tablePart", {"r:id": i}) for i in _ids_of("table", referenced)],  #466 (line in Coconut source)
            True))  #467 (line in Coconut source)
    return [  #470 (line in Coconut source)
        _File(path, _sml("worksheet"), "worksheet", contents),  #471 (line in Coconut source)
        *_relations_of(path, referenced),  #472 (line in Coconut source)
        *[file for _, file in referenced],  #473 (line in Coconut source)
        *drawing[1:]]  #474 (line in Coconut source)


# Pivot tables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sheet_files)  #398 (line in Coconut source)


def _pivot_files(xlsx: Xlsx) -> T.List[T.List[(_coconut.typing.Tuple[_File, _File, T.List[_File]])]]:  #481 (line in Coconut source)
    """
    For each sheet and each of its pivot tables, its file, the one of its cache
    (whose number is its position), and others that they need.
    """  #485 (line in Coconut source)
    sheets = dict(xlsx.sheets)  #486 (line in Coconut source)
    starts = scan((_coconut.operator.add), [len(sheet.pivotTables) for _, sheet in xlsx.sheets], 1)  #487 (line in Coconut source)

    def files_of(  #489 (line in Coconut source)
        i: int,  #490 (line in Coconut source)
        sheet: Worksheet,  #491 (line in Coconut source)
        table: T.Any) -> (  #492 (line in Coconut source)
        _coconut.typing.Tuple[_File, _File, T.List[_File]]):  #493 (line in Coconut source)
        files = renderPivotTableFiles(sheets.get(table.srcSheet, sheet).cells, i, table)  #494 (line in Coconut source)
        records = _File(  #495 (line in Coconut source)
            f"xl/pivotCache/pivotCacheRecords{i}.xml",  #496 (line in Coconut source)
            _sml("pivotCacheRecords"),  #497 (line in Coconut source)
            "pivotCacheRecords",  #498 (line in Coconut source)
            files.cacheRecords)  #499 (line in Coconut source)
        cache = _File(  #501 (line in Coconut source)
            f"xl/pivotCache/pivotCacheDefinition{i}.xml",  #502 (line in Coconut source)
            _sml("pivotCacheDefinition"),  #503 (line in Coconut source)
            "pivotCacheDefinition",  #504 (line in Coconut source)
            files.cacheDefinition)  #505 (line in Coconut source)
        file = _File(  #507 (line in Coconut source)
            f"xl/pivotTables/pivotTable{i}.xml",  #508 (line in Coconut source)
            _sml("pivotTable"),  #509 (line in Coconut source)
            "pivotTable",  #510 (line in Coconut source)
            files.table)  #511 (line in Coconut source)
        return file, cache, [  #513 (line in Coconut source)
            *_relations_of(file.path, [("rId1", cache),]),  #514 (line in Coconut source)
            *_relations_of(cache.path, [("rId1", records),]),  #515 (line in Coconut source)
            records]  #516 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(files_of, None,  #489 (line in Coconut source)
        lambda: {"int": lambda: int,  #490 (line in Coconut source)
        "Worksheet": lambda: Worksheet, "T": lambda: T,  #491 (line in Coconut source)
        "_coconut": lambda: _coconut, "_File": lambda: _File})  #493 (line in Coconut source)


    return [  #519 (line in Coconut source)
        [files_of(i, sheet, table) for i, table in enumerate(sheet.pivotTables, start)]  #520 (line in Coconut source)
        for start, (_, sheet) in zip(starts, xlsx.sheets)]  #521 (line in Coconut source)


# Everything:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pivot_files)  #481 (line in Coconut source)


@_coconut_tco  #528 (line in Coconut source)
def _core_document(time: _coconut.typing.Union[float, NominalDiffTime]) -> bytes:  #528 (line in Coconut source)
    _coconut_where_seconds_0 = secondsToNominalDiffTime(float(time))  #537 (line in Coconut source)
    _coconut_where_created_0 = formatTime(defaultTimeLocale, "%FT%TZ", posixSecondsToUTCTime(_coconut_where_seconds_0))  #538 (line in Coconut source)


    return _coconut_tail_call_of(document)(  #529 (line in Coconut source)
        "cp dc dcterms xsi",  #530 (line in Coconut source)
        "cp:coreProperties", {},  #531 (line in Coconut source)
        tag("dc:creator", {}, "xlsxwriter"),  #533 (line in Coconut source)
        tag("cp:lastModifiedBy", {}, "xlsxwriter"),  #534 (line in Coconut source)
        tag("dcterms:created", {"xsi:type": "dcterms:W3CDTF"}, _coconut_where_created_0))  #535 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_core_document)  #528 (line in Coconut source)


@_coconut_tco  #541 (line in Coconut source)
def _app_document(names: _coconut.typing.Sequence[str]) -> bytes:  #541 (line in Coconut source)
    return _coconut_tail_call_of(document)(  #542 (line in Coconut source)
        "app= vt",  #543 (line in Coconut source)
        "Properties", {},  #544 (line in Coconut source)
        tag("TotalTime", {}, "0"),  #546 (line in Coconut source)
        tag(  #547 (line in Coconut source)
            "HeadingPairs", {},  #548 (line in Coconut source)
            tag(  #550 (line in Coconut source)
                "vt:vector",  #551 (line in Coconut source)
                {"size": 2, "baseType": "variant"},  #552 (line in Coconut source)
                tag("vt:variant", {}, tag("vt:lpstr", {}, "Worksheets")),  #553 (line in Coconut source)
                tag("vt:variant", {}, tag("vt:i4", {}, str(len(names)))))),  #554 (line in Coconut source)
        tag(  #557 (line in Coconut source)
            "TitlesOfParts", {},  #558 (line in Coconut source)
            tag(  #560 (line in Coconut source)
                "vt:vector",  #561 (line in Coconut source)
                {"size": len(names), "baseType": "lpstr"},  #562 (line in Coconut source)
                *[tag("vt:lpstr", {}, escaped(name)) for name in names])))  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_app_document)  #541 (line in Coconut source)


@_coconut_tco  #569 (line in Coconut source)
def _custom_document(properties: T.Mapping[str, Variant]) -> bytes:  #569 (line in Coconut source)
    return _coconut_tail_call_of(document)("custom= vt", "Properties", {}, *[  #570 (line in Coconut source)
        tag(  #571 (line in Coconut source)
            "property",  #572 (line in Coconut source)
            {"fmtid": "{D5CDD505-2E9C-101B-9397-08002B2CF9AE}", "pid": i, "name": name},  #573 (line in Coconut source)
            variantToElement(x))  #574 (line in Coconut source)
        for i, (name, x) in enumerate(sorted(properties.items()), 2)])  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_custom_document)  #569 (line in Coconut source)


@_coconut_tco  #580 (line in Coconut source)
def content_types_document(files: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, str])]) -> bytes:  #580 (line in Coconut source)
    """The paths of files, and what's in them."""  #581 (line in Coconut source)
    return _coconut_tail_call_of(document)("ct=", "Types", {}, *[  #582 (line in Coconut source)
        tag("Override", {"PartName": "/" + path, "ContentType": kind})  #583 (line in Coconut source)
        for path, kind in files])  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(content_types_document)  #580 (line in Coconut source)


def _workbook_files(xlsx: Xlsx) -> T.List[_File]:  #588 (line in Coconut source)
    """The workbook's file, and then those that it needs."""  #589 (line in Coconut source)
    path = "xl/workbook.xml"  #590 (line in Coconut source)
    shared = _shared_strings((sheet for _, sheet in xlsx.sheets))  #591 (line in Coconut source)
    pivots = _pivot_files(xlsx)  #592 (line in Coconut source)
    first_tables = scan((_coconut.operator.add), [len(sheet.tables) for _, sheet in xlsx.sheets], 1)  #593 (line in Coconut source)
    sheets = [  #594 (line in Coconut source)
        _sheet_files(n, sheet, shared, [table for table, _, _ in tables], first_table)  #595 (line in Coconut source)
        for n, ((_, sheet), tables, first_table) in enumerate(  #596 (line in Coconut source)
            zip(xlsx.sheets, pivots, first_tables), 1)]  #597 (line in Coconut source)
    caches = [cache for tables in pivots for _, cache, _ in tables]  #600 (line in Coconut source)
    referenced = _numbered([  #601 (line in Coconut source)
        _File(  #602 (line in Coconut source)
            "xl/sharedStrings.xml",  #603 (line in Coconut source)
            _sml("sharedStrings"),  #604 (line in Coconut source)
            "sharedStrings",  #605 (line in Coconut source)
            shared_strings_document(shared)),  #606 (line in Coconut source)
        _File("xl/styles.xml", _sml("styles"), "styles", xlsx.styles),  #608 (line in Coconut source)
        *[files[0] for files in sheets],  #609 (line in Coconut source)
        *caches])  #610 (line in Coconut source)
    contents = document(  #612 (line in Coconut source)
        "= r",  #613 (line in Coconut source)
        "workbook", {},  #614 (line in Coconut source)
        tag("workbookPr", {"date1904": xlsx.dateBase == DateBase1904() or None}),  #616 (line in Coconut source)
        tag("bookViews", {}, tag("workbookView", {})),  #617 (line in Coconut source)
        tag("sheets", {}, *[  #618 (line in Coconut source)
            tag("sheet", {  #619 (line in Coconut source)
                "name": name,  #620 (line in Coconut source)
                "sheetId": n,  #621 (line in Coconut source)
                "state": None if sheet.state == "visible" else sheet.state,  #622 (line in Coconut source)
                "r:id": i})  #623 (line in Coconut source)
            for n, ((name, sheet), i) in enumerate(  #625 (line in Coconut source)
                zip(xlsx.sheets, _ids_of("worksheet", referenced)), 1)]),  #626 (line in Coconut source)
        listed("definedNames", [  #629 (line in Coconut source)
            tag("definedName", {"name": name, "localSheetId": sheet}, escaped(text))  #630 (line in Coconut source)
            for name, sheet, text in xlsx.definedNames]),  #631 (line in Coconut source)
        listed("pivotCaches", [  #633 (line in Coconut source)
            tag("pivotCache", {"cacheId": n, "r:id": i})  #634 (line in Coconut source)
            for n, i in enumerate(_ids_of("pivotCacheDefinition", referenced), 1)]))  #635 (line in Coconut source)
    return [  #638 (line in Coconut source)
        _File(path, _sml("sheet.main"), "officeDocument", contents),  #639 (line in Coconut source)
        *_relations_of(path, referenced),  #640 (line in Coconut source)
        *[file for _, file in referenced],  #641 (line in Coconut source)
        *[file for files in sheets for file in files[1:]],  #642 (line in Coconut source)
        *[file for tables in pivots for _, _, others in tables for file in others]]  #643 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_workbook_files)  #588 (line in Coconut source)


@_coconut_tco  #647 (line in Coconut source)
def fromXlsx(time: _coconut.typing.Union[float, NominalDiffTime], xlsx: Xlsx) -> bytes:  #647 (line in Coconut source)
    """
    fromXlsx :: POSIXTime -> Xlsx -> ByteString
    -- the time is when the workbook was made (getPOSIXTime, or seconds)
    """  #651 (line in Coconut source)
    workbook = _workbook_files(xlsx)  #652 (line in Coconut source)
    documents = [  #653 (line in Coconut source)
        workbook[0],  #654 (line in Coconut source)
        _File(  #655 (line in Coconut source)
            "docProps/core.xml",  #656 (line in Coconut source)
            "application/vnd.openxmlformats-package.core-properties+xml",  #657 (line in Coconut source)
            NAMESPACES["rel"] + "/metadata/core-properties",  #658 (line in Coconut source)
            _core_document(time)),  #659 (line in Coconut source)
        _File(  #661 (line in Coconut source)
            "docProps/app.xml",  #662 (line in Coconut source)
            _OFFICE + "extended-properties+xml",  #663 (line in Coconut source)
            "extended-properties",  #664 (line in Coconut source)
            _app_document([name for name, _ in xlsx.sheets])),  #665 (line in Coconut source)
        *([] if not xlsx.customProperties else [  #667 (line in Coconut source)
            _File(  #668 (line in Coconut source)
                "docProps/custom.xml",  #669 (line in Coconut source)
                _OFFICE + "custom-properties+xml",  #670 (line in Coconut source)
                "custom-properties",  #671 (line in Coconut source)
                _custom_document(xlsx.customProperties)),])]  #672 (line in Coconut source)
    # (pictures that are in several places have the same path)
    files = {file.path: file for file in (*documents, *workbook[1:])}  #677 (line in Coconut source)
    entries = [(  #678 (line in Coconut source)
            "[Content_Types].xml",  #680 (line in Coconut source)
            content_types_document(((path, file.contentType) for path, file in [  #681 (line in Coconut source)
                ("_rels/.rels", _File("", _RELATIONSHIPS, "", b"")), *files.items()]))), (  #682 (line in Coconut source)
            "_rels/.rels",  #686 (line in Coconut source)
            relationships(  #687 (line in Coconut source)
                ((i, file.relation, file.path) for i, file in _numbered(documents)))),  #688 (line in Coconut source)
        *[(path, file.contents) for path, file in files.items()]]  #691 (line in Coconut source)
    return _coconut_tail_call_of(_Zip.fromArchive)(  #693 (line in Coconut source)
        _Zip.Archive([  #694 (line in Coconut source)
                _Zip.toEntry(path, round(float(time)), contents)  #696 (line in Coconut source)
                for path, contents in entries]))  #697 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromXlsx)  #647 (line in Coconut source)


__all__ = [  #703 (line in Coconut source)
    "fromXlsx",]  #704 (line in Coconut source)
